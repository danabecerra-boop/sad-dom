#!/bin/sh
# Arranque de SAD DOM en contenedor.
#
# Hace tres cosas antes de cederle el control a s6:
#   1. Reconstruye /opt/sad-dom/.env desde las variables de entorno (los secretos viven en Coolify,
#      no en la imagen ni en el repo).
#   2. Siembra el estado de trabajo que el pipeline espera encontrar (data/ y data/inbox/).
#   3. Instala las skills y registra los jobs de cron, una sola vez: `hermes cron create` escribe en
#      /opt/data, que es volumen, así que sobreviven a los redeploys.
#
# Todo es idempotente: si el contenedor se reinicia, no duplica nada.

set -eu

SAD_DOM_HOME="${SAD_DOM_HOME:-/opt/sad-dom}"
export SAD_DOM_HOME

log() { printf '[sad-dom] %s\n' "$*"; }

# --- interruptor de pausa (PAUSA en la raíz del proyecto) ---------------------------------
# Permite detener al agente sin tocar Coolify: si existe el archivo PAUSA, el contenedor
# arranca pero no registra jobs ni ejecuta pipeline. Para reanudar, borrar el archivo.
if [ -f "$SAD_dom_HOME/PAUSA" ]; then
    log "PAUSA activa: $(head -1 "$SAD_dom_HOME/PAUSA" 2>/dev/null). El agente no trabaja."
    exec sleep infinity
fi

# --- 1. .env desde el entorno --------------------------------------------------------------
# Se escribe completo cada arranque: así, si una variable cambia en Coolify, el contenedor la toma
# sin reconstruir la imagen. Se listan solo las claves que el pipeline lee.
ENV_FILE="$SAD_DOM_HOME/.env"
: > "$ENV_FILE.chunks"
for k in WP_USER WP_APP_PASSWORD WP_SITE_URL WP_AUTH_HEADER \
         GCHAT_WEBHOOK_SADDOM \
         LITELLM_API_KEY LITELLM_BASE_URL \
         SAD_DOM_AUTOPUBLICAR_HASTA \
         GA4_CREDENTIALS_PATH GSC_SITE GSC_PREFIX; do
    eval "v=\${$k:-}"
    [ -n "$v" ] && printf '%s=%s\n' "$k" "$v" >> "$ENV_FILE.chunks"
done
mv "$ENV_FILE.chunks" "$ENV_FILE"
chmod 600 "$ENV_FILE"
log "variables escritas en .env: $(grep -c '=' "$ENV_FILE" || true)"

# Aviso explícito de lo que falta: un pipeline sin webhook no avisa, y eso no se nota hasta que
# nadie se entera de nada.
for k in WP_USER WP_APP_PASSWORD GCHAT_WEBHOOK_SADDOM LITELLM_API_KEY; do
    eval "v=\${$k:-}"
    [ -z "$v" ] && log "AVISO: $k sin valor — esa función no va a operar"
done

# Hermes vive en /opt/data: ahí van su .env y su config de modelo. Solo se escribe lo que falta,
# para no pisar una configuración hecha desde el panel.
mkdir -p /opt/data
if [ -n "${LITELLM_API_KEY:-}" ]; then
    grep -q '^LITELLM_API_KEY=' /opt/data/.env 2>/dev/null || \
        printf 'LITELLM_API_KEY=%s\n' "$LITELLM_API_KEY" >> /opt/data/.env
fi
if [ ! -f /opt/data/config.yaml ]; then
    cat > /opt/data/config.yaml <<YAML
model:
  default: "${SAD_DOM_MODEL:-deepseek/deepseek-v4-flash}"
  provider: "custom"
  base_url: "${LITELLM_BASE_URL:-https://alegra-litellm.alegra.com/v1}"
YAML
    log "config de modelo creada (primer arranque)"
fi

# --- 2. Estado de trabajo ------------------------------------------------------------------
mkdir -p "$SAD_DOM_HOME/data/inbox" "$SAD_DOM_HOME/data/drafts" "$SAD_DOM_HOME/data/auditoria" \
         "$SAD_DOM_HOME/data/investigacion" "$SAD_DOM_HOME/data/radar" "$SAD_DOM_HOME/logs"
[ -f "$SAD_DOM_HOME/data/estado.json" ] || echo '{"publicaciones": []}' > "$SAD_DOM_HOME/data/estado.json"
log "estado de trabajo en $SAD_DOM_HOME/data"

# --- 3. Skills y jobs ----------------------------------------------------------------------
# Las skills del repo viven en /opt/data/skills (volumen), que es donde Hermes las busca.
for s in sad-dom-blog sad-dom-auditor; do
    if [ -d "$SAD_DOM_HOME/skills/$s" ]; then
        mkdir -p "/opt/data/skills/alegra"
        cp -r "$SAD_DOM_HOME/skills/$s" "/opt/data/skills/alegra/" 2>/dev/null || \
            log "no se pudo copiar la skill $s"
    fi
done

if command -v hermes >/dev/null 2>&1; then
    # bash, no sh: el instalador usa BASH_SOURCE para ubicar el proyecto. Con `sh` (dash) la ruta
    # se resolvía como `/` y los jobs se creaban sin Workdir y sin los scripts --no-agent.
    if bash "$SAD_DOM_HOME/deploy/instalar_jobs.sh" >/tmp/jobs.log 2>&1; then
        log "jobs verificados: $(grep -c '^  +' /tmp/jobs.log || true) nuevo(s), $(grep -c '^  =' /tmp/jobs.log || true) ya existían"
    else
        log "AVISO: el instalador de jobs falló — revisar /tmp/jobs.log"
        tail -5 /tmp/jobs.log 2>/dev/null || true
    fi
else
    log "AVISO: no encuentro el CLI de Hermes; los jobs no se registran"
fi

# --- 4. s6 ---------------------------------------------------------------------------------
log "arrancando el árbol de supervisión"
exec /init /opt/hermes/docker/main-wrapper.sh "$@"

# --- 4. sincronizar el prompt de los jobs que ya existen ------------------------------------
# `hermes cron create` guarda el prompt DENTRO del job, y ese registro vive en /opt/data (volumen):
# sobrevive a los redeploys. Consecuencia medida en SAD COL el 21-11-2026: cambiar
# deploy/prompt-producir.txt en el repo NO cambiaba lo que el agente leía, y dos corridas seguidas
# siguieron con las reglas viejas. Aquí se reescribe el prompt de cada job desde su archivo, en
# cada arranque. Es idempotente y no toca horarios ni skills.
sincronizar_prompt() {
  nombre="$1"; archivo="$2"
  [ -f "$archivo" ] || return 0
  id=$(hermes cron list 2>/dev/null | awk -v n="$nombre" '
        /^[[:space:]]*[0-9a-f]{12}[[:space:]]+\[/ { id=$1 }
        /Name:/ { if ($2==n) print id }' | head -1)
  if [ -n "$id" ]; then
    if hermes cron edit "$id" --prompt "$(cat "$archivo")" >/dev/null 2>&1; then
      log "prompt sincronizado: $nombre"
    else
      log "AVISO: no se pudo sincronizar el prompt de $nombre"
    fi
  fi
}

sincronizar_prompt "sad-dom-producir"   "$SAD_DOM_HOME/deploy/prompt-producir.txt"
sincronizar_prompt "sad-dom-plan"       "$SAD_DOM_HOME/deploy/prompt-plan.txt"
sincronizar_prompt "sad-dom-auditor"    "$SAD_DOM_HOME/deploy/prompt-auditor.txt"
sincronizar_prompt "sad-dom-fuentes"      "$SAD_DOM_HOME/deploy/prompt-radar.txt"
