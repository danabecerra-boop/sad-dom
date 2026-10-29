# Desplegar SAD DOM en Coolify

Objetivo: el pipeline corre sin depender de la PC ni de una sesión abierta. Repo
`danabecerra-boop/sad-dom` (privado, rama `master`), Build Pack **Dockerfile**, **sin puertos y sin
dominio** (no atiende peticiones: corre cron), volumen para el estado de trabajo.

> Estado: el `Dockerfile` y `deploy/entrypoint.sh` están escritos contra la documentación de la
> imagen oficial de Hermes. **No se han construido todavía** (la máquina de desarrollo no tiene
> Docker): el primer deploy en Coolify es la validación real. Si el build falla, el log dice en qué
> capa, y se corrige ahí — no en el panel.

## Por qué la imagen oficial de Hermes

Los jobs no son scripts sueltos: son agentes (prompt + skill + cron). La imagen
`nousresearch/hermes-agent` ya trae el intérprete, el planificador de cron y el árbol de supervisión
(s6) que mantiene el proceso vivo. Un contenedor de Python pelado obligaría a reescribir los jobs con
modelo, que es justo lo que no se quiere.

## 1. Llave de despliegue (antes de tocar el panel)

Coolify necesita clonar un repo privado. Con la GitHub App no se puede: `coolify-agentes` solo ve los
repos que un **owner** de la organización autorizó, y este repo es de cuenta personal. Se usa **deploy
key**.

```bash
# ed25519, NO rsa: GitHub rechaza las RSA de 2048 bits que genera Coolify.
ssh-keygen -t ed25519 -N '' -C 'coolify-sad-dom' -f coolify_sad_dom

gh api repos/danabecerra-boop/sad-dom/keys -X POST \
  -f title="coolify-sad-dom-$(date +%Y%m%d)" \
  -f key="$(cat coolify_sad_dom.pub)" -F read_only=true

# Probar ANTES de seguir: si esto no devuelve el SHA de master, el problema es la llave.
GIT_SSH_COMMAND="ssh -i coolify_sad_dom -o IdentitiesOnly=yes -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/dev/null" \
  git ls-remote git@github.com:danabecerra-boop/sad-dom.git refs/heads/master
```

Si GitHub responde `key is already in use`, esa llave ya está registrada en otro repo: se genera un
par nuevo, no se reutiliza.

## 2. Crear el recurso en el panel

`https://coolify.alegra.com` está detrás de Google IAP y su API no es utilizable desde la CLI
(`Invalid IAP credentials` / 401 aunque el token sea válido). Esto se hace en el panel.

```
+ New → Private Git Repository (with Deploy Key)
  Server          agentes-autoservicio
  Private Key     ← el selector de la llave privada (¡solo aparece al CREAR!)
  Repository URL  git@github.com:danabecerra-boop/sad-dom.git
  Branch          master
  Build Pack      Dockerfile
```

Dos tropiezos ya pagados en otro proyecto:

- **El campo de la llave privada existe al crear, no al editar.** Una app creada sin llave hay que
  recrearla; no hay dónde pegarla después.
- **No perseguir la llave efímera** que aparece en el log (`id_rsa_coolify_xxxx`): cambia en cada
  intento. La que sirve es la que se asigna en el formulario.

## 3. Volúmenes

Sin volumen, cada redeploy borra el estado y el pipeline cree que nunca publicó nada: vuelve a
producir lo mismo y el dedupe deja de funcionar.

| Volumen | Monta en | Por qué |
|---|---|---|
| `sad-dom-data` | `/opt/sad-dom/data` | plan, borradores, estado, borradores publicados |
| `sad-dom-hermes` | `/opt/data` | config de Hermes, cron registrado, skills, sesiones |

## 4. Variables de entorno

Los secretos se inyectan aquí, nunca en la imagen ni en el repo. Se copian del `.env` real (el de la
PC suele estar viejo: la fuente de verdad es el que corre en producción).

| Variable | Para qué |
|---|---|
| `WP_USER`, `WP_APP_PASSWORD` | publicación en WordPress (Application Password, no la clave del usuario) |
| `WP_BASE_URL` | `https://siemprealdia.co/republica-dominicana` |
| `GCHAT_WEBHOOK_SADDOM` | avisos al canal del equipo |
| `LITELLM_API_KEY`, `LITELLM_BASE_URL` | gateway de modelos de Alegra |
| `SAD_DOM_MODEL` | modelo de las corridas |
| `SAD_DOM_AUTOPUBLICAR_HASTA` | `VERDE` = publica solo lo que pasó las tres compuertas (`NUNCA` es el interruptor de pánico) |
| `GA4_CREDENTIALS_PATH` | ruta al JSON del service account (montarlo como archivo, no como variable) |

El entrypoint escribe `/opt/sad-dom/.env` con esas variables en cada arranque y avisa por log de las
que falten. Un `AVISO: GCHAT_WEBHOOK_SADDOM sin valor` significa que el pipeline publica pero nadie
se entera.

## 5. Qué tiene que decir el log

Un deploy sano pasa por:

```
[import] ... commit sha ...
Building docker image started / completed
New container started
[sad-dom] variables escritas en .env: N
[sad-dom] estado de trabajo en /opt/sad-dom/data
[sad-dom] jobs verificados: 8 nuevo(s), 0 ya existían
[sad-dom] arrancando el árbol de supervisión
```

Si aparece `AVISO` con nombres de variables, falta cargarlas. Si el instalador de jobs falla, el log
deja las últimas líneas de `/tmp/jobs.log`.

## 6. Verificar de verdad (el panel en verde no prueba nada)

1. **Runtime Logs** con las líneas de arriba.
2. Al día siguiente, en el canal: la pieza de las 08:00 y su enlace.
3. En WordPress: el post con fecha de hoy y `status=publish`.
4. `data/estado.json` (volumen) con la publicación registrada.

## 7. Cerrar el cron viejo

**Comprobado el 29-10-2026: no hay cron viejo que apagar.** El pipeline nunca corrió en el VPS —`/opt`
tiene `comunidades-alegra`, `growth-radar`, `sad-social` y `social-radar`, y el cron del sistema no
tiene nada de SAD DOM— ni está programado en la PC. Hasta hoy el pipeline solo se ejecutó a mano, así
que el contenedor es el primer lugar donde va a correr solo.

La advertencia sigue valiendo para el futuro: si algún día conviven el contenedor y otro host con los
mismos jobs, hay **dos productores** escribiendo en el mismo WordPress y dos piezas del mismo tema
compitiendo. Antes de dar un deploy por bueno en esa situación, pausar el otro (`hermes cron pause
<nombre>`).
