<p align="center">
  <h1 align="center">freellms</h1>
  <!-- AUTO_STATS -->
  <p align="center"><strong>330 API de LLM gratuitas de 29 proveedores</strong> — encuentra, compara y configura modelos gratuitos en segundos.</p>
<!-- END_AUTO_STATS -->
</p>

<p align="center">
  <a href="https://freellms.org" target="_blank" rel="noopener"><strong>🌐 Visita freellms.org</strong></a> —
  <a href="https://freellms.org/models" target="_blank" rel="noopener">Explorar modelos</a> ·
  <a href="https://freellms.org/config" target="_blank" rel="noopener">Generador de configuración</a> ·
  <a href="https://freellms.org/free-llm-api-keys" target="_blank" rel="noopener">Claves API</a>
</p>

<p align="center">
  <img alt="Logotipos de proveedores" src="assets/provider-logos-marquee.svg" width="100%" />
</p>

<!-- AUTO_UPDATE_BADGE -->
  <p align="center"><strong>🔄 Datos actualizados diariamente desde <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a></strong> — Última actualización: 2026-12-20</p>
<!-- END_AUTO_UPDATE_BADGE -->

<p align="center">
  🌐 <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <strong>Español</strong> · <a href="README.la.md">Latine</a>
</p>

---

## Por qué existe este proyecto

Encontrar una API de LLM gratuita no debería requerir revisar decenas de README de GitHub, crear cuentas en varias plataformas o adivinar qué modelos todavía tienen un nivel gratuito.

Este repositorio es un **directorio estructurado y legible por máquinas** de API de LLM gratuitas: límites de velocidad, ventanas de contexto, fragmentos de configuración y enlaces directos para obtener claves API. Se actualiza a diario.

**Por qué este repositorio y <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a>:**

- ✅ **Siempre actualizado** — datos renovados diariamente mediante supervisión automatizada, no una lista estática antigua
- ✅ **Transparencia sobre tarjetas** — indica qué proveedores requieren tarjeta, verificación telefónica o nada
- ✅ **Configuraciones en un clic** — fragmentos listos para Claude Code, Cursor, Codex, Aider y más de 10 herramientas
- ✅ **Comparación lado a lado** — compara ventanas de contexto, límites de velocidad y modalidades al instante

---

## Cómo usarlo — 3 pasos

1. **Elige un proveedor** — consulta el [Directorio de proveedores](#directorio-de-proveedores). Empieza con **Groq** (sin tarjeta de crédito y 30 RPM gratis).
2. **Obtén tu clave API** — pulsa cualquier enlace [Obtener clave →](#referencia-rápida--url-base-y-claves-api), regístrate (normalmente basta un correo) y copia la clave. Tarda menos de un minuto.
3. **Configúrala** — copia la URL base y el ID del modelo, y pégalos en los ejemplos de [Inicio rápido](#inicio-rápido--usa-cualquier-api-gratuita-en-30-segundos).

¿Quieres configurar una herramienta concreta? <a href="https://freellms.org/config/#claude-code" target="_blank" rel="noopener">Claude Code</a> · <a href="https://freellms.org/config/#cursor" target="_blank" rel="noopener">Cursor</a> · <a href="https://freellms.org/config/#codex" target="_blank" rel="noopener">Codex</a> · <a href="https://freellms.org/config/#openhuman" target="_blank" rel="noopener">OpenHuman</a> · <a href="https://freellms.org/config/#opencode" target="_blank" rel="noopener">OpenCode</a> · <a href="https://freellms.org/config/#openclaw" target="_blank" rel="noopener">OpenClaw</a> — configuraciones en un clic en <a href="https://freellms.org/config" target="_blank" rel="noopener">freellms.org/config</a>.



## Inicio rápido — Usa cualquier API gratuita en 30 segundos

**¿Nunca has usado una API?** La ruta más sencilla es abrir <a href="https://console.groq.com/keys" target="_blank" rel="noopener">console.groq.com/keys</a>, registrarte con un correo (sin tarjeta), copiar la clave gratuita y pegarla en cualquiera de los ejemplos. Estará funcionando en menos de un minuto.

Todos los proveedores siguientes exponen un **endpoint compatible con OpenAI**. Cualquier herramienta que acepte `baseURL` y `apiKey` funciona: basta sustituir la URL base y la clave.

### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",  # gratis, sin tarjeta
    api_key="GROQ_API_KEY",                     # obtener en console.groq.com/keys
)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",            # consulta la tabla de mejores modelos
    messages=[{"role": "user", "content": "¡Hola!"}],
)
print(response.choices[0].message.content)
# Nivel gratuito de Groq: 30 RPM y 14.400 RPD, suficiente para uso personal
```

### Codex CLI

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="tu-clave-groq"          # obtener en console.groq.com/keys
codex --model "llama-3.3-70b-versatile"
```

### Cursor

```
Ajustes → Modelos → Añadir modelo
  Nombre del modelo: llama-3.3-70b-versatile
  URL base: https://api.groq.com/openai/v1
  Clave API: tu-clave-groq                     # obtener en console.groq.com/keys
```

### Claude Code

```bash
# Claude Code necesita una API compatible con Anthropic; usa OpenRouter
export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
export ANTHROPIC_AUTH_TOKEN="sk-or-v1-your-key"  # openrouter.ai/keys
export ANTHROPIC_API_KEY=""                       # must be empty
# Nota: los modelos Anthropic de OpenRouter requieren una recarga única de 10 USD
```

### ¿Usas otras herramientas?

La mayoría de herramientas de desarrollo con IA aceptan endpoints personalizados. Apúntalas a cualquiera de los proveedores anteriores y obtén su clave gratuita:

- **Claude Code** — define `ANTHROPIC_BASE_URL` y `ANTHROPIC_AUTH_TOKEN`. <a href="https://freellms.org/config/#claude-code" target="_blank" rel="noopener">Paso a paso →</a>
- **Cursor** — Ajustes → Modelos → Añadir modelo. <a href="https://freellms.org/config/#cursor" target="_blank" rel="noopener">Paso a paso →</a>
- **Codex CLI** — define `OPENAI_BASE_URL` y `OPENAI_API_KEY`. <a href="https://freellms.org/config/#codex" target="_blank" rel="noopener">Paso a paso →</a>
- **OpenHuman** — edita `config.toml`. <a href="https://freellms.org/config/#openhuman" target="_blank" rel="noopener">Paso a paso →</a>
- **Aider** — edita `.aider.conf.yml`.
- **Cline** (VS Code) — ajustes del proveedor de API.
- **Open WebUI** — Ajustes → Conexiones.

Más configuraciones listas para copiar en <a href="https://freellms.org/config" target="_blank" rel="noopener"><strong>freellms.org/config/</strong></a>.

> **Todos los proveedores, URL base y enlaces de claves API** están en la [Referencia rápida](#referencia-rápida--url-base-y-claves-api).


---

## Directorio de proveedores

### ⚡ Niveles gratuitos permanentes

Estos proveedores ofrecen un **nivel gratuito permanente**; la mayoría no requiere tarjeta de crédito.

<!-- BEGIN_PERMANENT_FREE -->
| Proveedor | Modelos gratuitos | ¿Tarjeta de crédito? | Contexto máximo | Modalidades | Obtener clave API |
|---|---|---|---|---|---|
| NVIDIA NIM | 85 | Verificación telefónica | 1M | audio, embedding, image, reasoning, rerank, text, video, vision | <a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">→</a> |
| ModelScope | 35 | Registro | 1M | audio, image, reasoning, text, video, vision | <a href="https://modelscope.cn/my/myaccesstoken" target="_blank" rel="noopener">→</a> |
| Cloudflare Workers AI | 25 | No | 10M | code, image, reasoning, text, video | <a href="https://dash.cloudflare.com/profile/api-tokens" target="_blank" rel="noopener">→</a> |
| Google Gemini | 15 | No | 1M | audio, image, pdf, reasoning, text, video, vision | <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">→</a> |
| LLM7.io | 11 | No | 1M | audio, code, image, pdf, reasoning, text, video, vision | <a href="https://token.llm7.io" target="_blank" rel="noopener">→</a> |
| OVHcloud AI Endpoints | 8 | Registro | 262K | audio, code, image, reasoning, text, video | <a href="https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/" target="_blank" rel="noopener">→</a> |
| Groq | 9 | No | 262K | image, reasoning, text | <a href="https://console.groq.com/keys" target="_blank" rel="noopener">→</a> |
| Mistral AI | 10 | No | 256K | code, image, text | <a href="https://console.mistral.ai/api-keys" target="_blank" rel="noopener">→</a> |
| Cohere | 10 | No | 436K | image, text | <a href="https://dashboard.cohere.com/api-keys" target="_blank" rel="noopener">→</a> |
| Kilo Code | 16 | No | 1M | audio, code, image, reasoning, text, video | <a href="https://kilo.ai" target="_blank" rel="noopener">→</a> |
| Ollama Cloud | 2 | Registro | 1M | code, image, reasoning, text, video | <a href="https://ollama.com/settings/keys" target="_blank" rel="noopener">→</a> |
| OpenCode Zen | 20 | Registro | 1M | audio, reasoning, vision | <a href="https://opencode.ai/auth" target="_blank" rel="noopener">→</a> |
| Cerebras | 8 | No | 131K | image, reasoning, text | <a href="https://cloud.cerebras.ai/" target="_blank" rel="noopener">→</a> |
| Aion Labs | 4 | Registro | 131K | text | <a href="https://www.aionlabs.ai" target="_blank" rel="noopener">→</a> |
| Hugging Face | 7 | No | 131K | code, text | <a href="https://huggingface.co/settings/tokens" target="_blank" rel="noopener">→</a> |
| Agnes AI | 6 | Registro | 256K | image, text, video, vision | <a href="https://platform.agnes-ai.com/settings/apiKeys" target="_blank" rel="noopener">→</a> |
| Alibaba Cloud Model Studio | 5 | Registro | 1M | code, image, text | <a href="https://bailian.console.alibabacloud.com/?apiKey=1" target="_blank" rel="noopener">→</a> |
| Gonka Broker | 4 | No | 400K | image, pdf, reasoning, text, video | <a href="https://app.gonkabroker.com/signup" target="_blank" rel="noopener">→</a> |
| Z AI (Zhipu AI) | 4 | No | 200K | image, reasoning, text, video | <a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener">→</a> |
| SambaNova | 4 | Registro | 128K | image, reasoning, text | <a href="https://cloud.sambanova.ai/apis" target="_blank" rel="noopener">→</a> |
| SiliconFlow | 2 | Registro | 131K | text | <a href="https://cloud.siliconflow.cn/account/ak" target="_blank" rel="noopener">→</a> |
| xAI | 3 | Registro | 2M | text | <a href="https://console.x.ai" target="_blank" rel="noopener">→</a> |
| Chutes.ai | 2 | Registro | 131K | reasoning, text | <a href="https://chutes.ai/" target="_blank" rel="noopener">→</a> |
| Glhf.chat | 2 | Registro | 131K | text | <a href="https://glhf.chat/" target="_blank" rel="noopener">→</a> |
| AI21 Labs | 2 | Registro | 256K | text | <a href="https://studio.ai21.com/account/api-key" target="_blank" rel="noopener">→</a> |
| DeepSeek | 2 | Registro | 128K | text | <a href="https://platform.deepseek.com/api_keys" target="_blank" rel="noopener">→</a> |
| Nscale | 2 | Registro | 128K | text | <a href="https://console.nscale.com/" target="_blank" rel="noopener">→</a> |
| Nebius | 1 | Registro | 128K | text | <a href="https://studio.nebius.com/settings/api-keys" target="_blank" rel="noopener">→</a> |
<!-- END_PERMANENT_FREE -->

### 💰 Créditos renovables

Proveedores que renuevan periódicamente créditos gratuitos.

<!-- BEGIN_RENEWABLE -->
| Proveedor | Modelos gratuitos | Modelo de crédito | Contexto máximo | Modalidades | Obtener clave API |
|---|---|---|---|---|---|
| OpenRouter | 26 | Nivel gratuito + $10 topup → 1K RPD | 1M | audio, code, embeddings, image, reasoning, rerank, speech, text, video | <a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">→</a> |
<!-- END_RENEWABLE -->

## Referencia rápida — URL base y claves API

<!-- BEGIN_QUICK_REF -->
| Proveedor | URL base | Obtener clave API | ¿Tarjeta de crédito? |
|---|---|---|---|
| NVIDIA NIM | `https://integrate.api.nvidia.com/v1` | <a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">Obtener clave →</a> | Verificación telefónica |
| ModelScope | `https://api-inference.modelscope.cn/v1` | <a href="https://modelscope.cn/my/myaccesstoken" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| Cloudflare Workers AI | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run` | <a href="https://dash.cloudflare.com/profile/api-tokens" target="_blank" rel="noopener">Obtener clave →</a> | No |
| OpenRouter | `https://openrouter.ai/api/v1` | <a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| Google Gemini | `https://generativelanguage.googleapis.com/v1beta` | <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">Obtener clave →</a> | No |
| LLM7.io | `https://api.llm7.io/v1` | <a href="https://token.llm7.io" target="_blank" rel="noopener">Obtener clave →</a> | No |
| OVHcloud AI Endpoints | `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1` | <a href="https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| Groq | `https://api.groq.com/openai/v1` | <a href="https://console.groq.com/keys" target="_blank" rel="noopener">Obtener clave →</a> | No |
| Mistral AI | `https://api.mistral.ai/v1` | <a href="https://console.mistral.ai/api-keys" target="_blank" rel="noopener">Obtener clave →</a> | No |
| Cohere | `https://api.cohere.com/v2` | <a href="https://dashboard.cohere.com/api-keys" target="_blank" rel="noopener">Obtener clave →</a> | No |
| Kilo Code | `https://api.kilo.ai/api/gateway` | <a href="https://kilo.ai" target="_blank" rel="noopener">Obtener clave →</a> | No |
| Ollama Cloud | `https://ollama.com/v1` | <a href="https://ollama.com/settings/keys" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| OpenCode Zen | `https://opencode.ai/zen/v1` | <a href="https://opencode.ai/auth" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| Cerebras | `https://api.cerebras.ai/v1` | <a href="https://cloud.cerebras.ai/" target="_blank" rel="noopener">Obtener clave →</a> | No |
| Aion Labs | `https://api.aionlabs.ai/v1` | <a href="https://www.aionlabs.ai" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| Hugging Face | `https://router.huggingface.co/v1` | <a href="https://huggingface.co/settings/tokens" target="_blank" rel="noopener">Obtener clave →</a> | No |
| Agnes AI | `https://apihub.agnes-ai.com/v1` | <a href="https://platform.agnes-ai.com/settings/apiKeys" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| Alibaba Cloud Model Studio | `https://dashscope-intl.aliyuncs.com/compatible-mode/v1` | <a href="https://bailian.console.alibabacloud.com/?apiKey=1" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| Gonka Broker | `https://proxy.gonkabroker.com/v1` | <a href="https://app.gonkabroker.com/signup" target="_blank" rel="noopener">Obtener clave →</a> | No |
| Z AI (Zhipu AI) | `https://open.bigmodel.cn/api/paas/v4` | <a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener">Obtener clave →</a> | No |
| SambaNova | `https://api.sambanova.ai/v1` | <a href="https://cloud.sambanova.ai/apis" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| SiliconFlow | `https://api.siliconflow.cn/v1` | <a href="https://cloud.siliconflow.cn/account/ak" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| xAI | `https://api.x.ai/v1` | <a href="https://console.x.ai" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| Chutes.ai | `https://llm.chutes.ai/v1` | <a href="https://chutes.ai/" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| Glhf.chat | `https://glhf.chat/api/openai/v1` | <a href="https://glhf.chat/" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| AI21 Labs | `https://api.ai21.com/studio/v1` | <a href="https://studio.ai21.com/account/api-key" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| DeepSeek | `https://api.deepseek.com/v1` | <a href="https://platform.deepseek.com/api_keys" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| Nscale | `https://inference.api.nscale.com/v1` | <a href="https://console.nscale.com/" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
| Nebius | `https://api.studio.nebius.com/v1` | <a href="https://studio.nebius.com/settings/api-keys" target="_blank" rel="noopener">Obtener clave →</a> | Registro |
<!-- END_QUICK_REF -->

## Mejores modelos gratuitos por proveedor

<!-- BEGIN_BEST_MODELS -->
| Proveedor | Mejor modelo gratuito | ID del modelo | Contexto máximo | Límite de velocidad |
|---|---|---|---|---|
| NVIDIA NIM | z-ai/glm-5.3-flash | `z-ai/glm-5.3-flash` | 1M | Up to 40 RPM |
|  | moonshotai/kimi-k3.1-pro | `moonshotai/kimi-k3.1-pro` | 1M | Up to 40 RPM |
|  | deepseek-ai/deepseek-v4.1-flash | `deepseek-ai/deepseek-v4.1-flash` | 1M | Up to 40 RPM |
| ModelScope | Qwen/Qwen3.8-Flash-Next | `Qwen/Qwen3.8-Flash-Next` | 8K | 2,000 RPD total; <=500 RPD/model (dynamic) |
|  | deepseek-ai/DeepSeek-V4.1-Flash | `deepseek-ai/DeepSeek-V4.1-Flash` | 8K | 2,000 RPD total; <=500 RPD/model (dynamic) |
|  | Qwen/Qwen3.8-27B | `Qwen/Qwen3.8-27B` | 8K | 2,000 RPD total; <=500 RPD/model (dynamic) |
| Cloudflare Workers AI | @cf/deepseek-ai/deepseek-v4.1-flash-1214 | `@cf/deepseek-ai/deepseek-v4.1-flash-1214` | 8K | 10K neurons/day (shared) |
|  | @cf/qwen/qwen3.8-27b | `@cf/qwen/qwen3.8-27b` | 8K | 10K neurons/day (shared) |
|  | @cf/google/gemma-4-26b-a4b-it | `@cf/google/gemma-4-26b-a4b-it` | 256K | 10K neurons/day (shared) |
|  | @cf/openai/gpt-oss-120b | `@cf/openai/gpt-oss-120b` | 128K | 10K neurons/day (shared) |
| OpenRouter | Z.ai: GLM 5.3 (gratuito) | `z-ai/glm-5.3:free` | 1M | 200 req/day (free tier) |
|  | Crouton Alpha | `stealth/crouton-alpha` | 1M | 200 req/day (free tier) |
|  | NVIDIA: Nemotron 3 Ultra (gratuito) | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1M | 200 req/day (free tier) |
| Google Gemini | Gemini Helium | `gemini-helium` | 1M | Varies by model and account |
|  | Gemini 4 Hydrogen | `gemini-4-hydrogen` | 1M | Varies by model and account |
|  | Gemini 3.8 Flash | `gemini-3.8-flash` | 1M | Ver proveedor |
| LLM7.io | DeepSeek-V4-Flash-0731 | `DeepSeek-V4-Flash-0731` | 400K | 60 RPM, 250 req/hr (free token) |
|  | GLM-5.3-Flash | `glm-5.3-flash` | 1M | 60 RPM, 250 req/hr (free token) |
|  | GLM-5.2 | `glm-5.2` | 1M | 60 RPM, 250 req/hr (free token) |
| OVHcloud AI Endpoints | Qwen3.8-27B | `qwen3.8-27b` | 262K | 2 RPM (anonymous) |
|  | Qwen3.6-27B | `qwen3.6-27b` | 262K | 2 RPM (anonymous) |
|  | Qwen3.5-397B-A17B | `qwen3.5-397b-a17b` | 262K | 2 RPM (anonymous) |
| Groq | qwen/qwen3.8-27b | `qwen/qwen3.8-27b` | 131K | 10 RPM, 100 RPD, 8,000 TPM, 200,000 TPD |
|  | openai/gpt-oss-120b | `openai/gpt-oss-120b` | 131K | 30 RPM, 1,000 RPD, 8,000 TPM, 200,000 TPD |
|  | openai/gpt-oss-20b | `openai/gpt-oss-20b` | 131K | 30 RPM, 1,000 RPD, 8,000 TPM, 200,000 TPD |
| Mistral AI | Mistral Medium 3.5 (128B) | `mistral-medium-3-5-128b` | 256K | ~1 RPS, 500K TPM |
|  | Codestral | `codestral` | 128K | ~1 RPS, 500K TPM |
|  | Mistral Small 4 | `mistral-small-4` | 256K | ~1 RPS, 500K TPM |
| Cohere | Command R+ | `command-r` | 128K | 20 RPM |
|  | Command R7B | `command-r7b` | 128K | 20 RPM |
|  | Command A (111B) | `command-a-111b` | 256K | 20 RPM |
| Kilo Code | recursive/flint-v1.0:free | `recursive/flint-v1.0:free` | 262K | 200 req/hr |
|  | xingchen-agi/xing4.0-29b-a4b:free | `xingchen-agi/xing4.0-29b-a4b:free` | 262K | 200 req/hr |
|  | nvidia/nemotron-3-ultra-550b-a55b:free | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1M | 200 req/hr |
| Ollama Cloud | deepseek-v4-pro:0813 | `deepseek-v4-pro:0813` | 1M | Session/weekly limits (unpublished) |
|  | minimax-m3 | `minimax-m3` | 512K | Session/weekly limits (unpublished) |
| OpenCode Zen | glm-5.2 | `glm-5.2` | 1M | Varies |
|  | deepseek-v4-flash | `deepseek-v4-flash` | 1M | Varies |
|  | glm-5 | `glm-5` | 205K | Varies |
| Cerebras | <a href="https://freellms.org/models/cerebras/llama3-1-70b" target="_blank" rel="noopener">Llama 3.1 70B</a> | `llama3.1-70b` | 131K | Ver proveedor |
|  | <a href="https://freellms.org/models/cerebras/gpt-oss-120b" target="_blank" rel="noopener">gpt-oss-120b</a> | `gpt-oss-120b` | 131K | 5 RPM, 30K TPM, 1M TPD |
| Aion Labs | aion-labs-aion-3-0 | `aion-labs-aion-3-0` | 128K | 15 RPM, 20K TPD |
|  | aion-labs-aion-3-0-mini | `aion-labs-aion-3-0-mini` | 128K | 15 RPM, 20K TPD |
|  | aion-labs-aion-2-0 | `aion-labs-aion-2-0` | 128K | 15 RPM, 20K TPD |
| Hugging Face | <a href="https://freellms.org/models/hugging-face/meta-llama-3-1-8b-instruct" target="_blank" rel="noopener">Meta-Llama-3.1-8B-Instruct</a> | `meta-llama/Llama-3.1-8B-Instruct` | 128K | Medido por créditos |
|  | <a href="https://freellms.org/models/hugging-face/gemma-3-4b-it" target="_blank" rel="noopener">gemma-3-4b-it</a> | `google/gemma-3-4b-it` | 131K | Medido por créditos |
|  | <a href="https://freellms.org/models/hugging-face/qwen2-5-coder-7b-instruct" target="_blank" rel="noopener">Qwen2.5-Coder-7B-Instruct</a> | `Qwen/Qwen2.5-Coder-7B-Instruct` | 131K | Medido por créditos |
| Agnes AI | agnes-3.0-flash | `agnes-3.0-flash` | 256K | Dynamic (30 RPM) |
|  | agnes-2.5-flash | `agnes-2.5-flash` | 256K | Dynamic (30 RPM) |
|  | agnes-video-2.5-flash | `agnes-video-2.5-flash` | 4K | 2 RPM |
| Alibaba Cloud Model Studio | Qwen3-Max | `qwen3-max` | 128K | Por nivel y región |
|  | Qwen3-Plus | `qwen3-plus` | 1M | Por nivel y región |
|  | Qwen3-VL-Plus | `qwen3-vl-plus` | 128K | Por nivel y región |
| Gonka Broker | zai-org/GLM-5.3-Flash | `zai-org-glm-5-3-flash` | 400K | ~1M tokens/month (shared, varies by model) |
|  | deepseek-ai/DeepSeek-V4-Flash-0731 | `deepseek-ai-deepseek-v4-flash-0731` | 400K | ~1M tokens/month (shared, varies by model) |
|  | MiniMaxAI/MiniMax-M2.7 | `minimaxai-minimax-m2-7` | 200K | ~1M tokens/month (shared, varies by model) |
| Z AI (Zhipu AI) | <a href="https://freellms.org/models/z-ai-zhipu-ai/glm-4-7-flash" target="_blank" rel="noopener">GLM-4.7-Flash</a> | `glm-4.7-flash` | 200K | 1 solicitud simultánea |
|  | <a href="https://freellms.org/models/z-ai-zhipu-ai/glm-4-5-flash" target="_blank" rel="noopener">GLM-4.5-Flash</a> | `glm-4.5-flash` | 128K | 1 solicitud simultánea |
|  | <a href="https://freellms.org/models/z-ai-zhipu-ai/glm-4-6v-flash" target="_blank" rel="noopener">GLM-4.6V-Flash</a> | `glm-4.6v-flash` | 128K | 1 solicitud simultánea |
| SambaNova | <a href="https://freellms.org/models/sambanova/deepseek-v3-1" target="_blank" rel="noopener">DeepSeek-V3.1</a> | `DeepSeek-V3.1` | 128K | 20 RPM, 20 RPD, 200K TPD |
|  | <a href="https://freellms.org/models/sambanova/deepseek-v3-2-preview" target="_blank" rel="noopener">DeepSeek-V3.2 (Vista previa)</a> | `DeepSeek-V3.2` | 128K | 20 RPM, 20 RPD, 200K TPD |
|  | <a href="https://freellms.org/models/sambanova/minimax-m2-7" target="_blank" rel="noopener">MiniMax-M2.7</a> | `MiniMax-M2.7` | 128K | 20 RPM, 20 RPD, 200K TPD |
| SiliconFlow | XingChenAGI/Xing4.0-29B | `xingchenagi-xing4-0-29b` | N/A | Ver proveedor |
|  | tencent/Hunyuan-MT-7B | `tencent-hunyuan-mt-7b` | N/A | Ver proveedor |
| xAI | grok-4.3 | `grok-4-3` | 1M | Basado en créditos |
|  | grok-4.1-fast | `grok-4-1-fast` | 2M | Basado en créditos |
|  | grok-3-mini | `grok-3-mini` | 131K | Basado en créditos |
| Chutes.ai | <a href="https://freellms.org/models/chutes-ai/deepseek-ai-deepseek-r1" target="_blank" rel="noopener">DeepSeek-R1</a> | `deepseek-ai/DeepSeek-R1` | 131K | Impulsado por la comunidad, sin límite estricto |
|  | <a href="https://freellms.org/models/chutes-ai/meta-llama-meta-llama-3-1-70b-instruct" target="_blank" rel="noopener">Llama 3.1 70B</a> | `meta-llama/Meta-Llama-3.1-70B-Instruct` | 131K | Impulsado por la comunidad, sin límite estricto |
| Glhf.chat | <a href="https://freellms.org/models/glhf-chat/meta-llama-meta-llama-3-1-70b-instruct-2" target="_blank" rel="noopener">Llama 3.1 70B</a> | `meta-llama/Meta-Llama-3.1-70B-Instruct` | 131K | Ilimitado para modelos gratuitos |
|  | <a href="https://freellms.org/models/glhf-chat/mistralai-mixtral-8x7b-instruct-v0-1" target="_blank" rel="noopener">Mixtral 8x7B</a> | `mistralai/Mixtral-8x7B-Instruct-v0.1` | 32K | Ilimitado para modelos gratuitos |
| AI21 Labs | Jamba Large 1.7 | `jamba-large-1.7` | 256K | 200 RPM, 10 RPS |
|  | Jamba Mini 2 | `jamba-mini-2` | 256K | 200 RPM, 10 RPS |
| DeepSeek | deepseek-chat (V3.2) | `deepseek-chat` | 128K | Dinámico |
|  | deepseek-reasoner (R1) | `deepseek-reasoner` | 128K | Dinámico |
| Nscale | Llama-3.3-70B-Instruct | `llama-3-3-70b-instruct` | 128K | Uso razonable |
|  | DeepSeek-R1-Distill-Llama-70B | `deepseek-r1-distill-llama-70b` | 128K | Uso razonable |
| Nebius | Qwen3-235B-A22B | `Qwen/Qwen3-235B-A22B` | 128K | Por nivel |
<!-- END_BEST_MODELS -->



### 🖥️ Local o autoalojado (ilimitado, privado y gratuito para siempre)

| Herramienta | Tipo | Características |
|---|---|---|
| <a href="https://ollama.com" target="_blank" rel="noopener">Ollama</a> | CLI + API | Más de 100 modelos, aceleración GPU, endpoint compatible con OpenAI |
| <a href="https://lmstudio.ai" target="_blank" rel="noopener">LM Studio</a> | Interfaz de escritorio | Cualquier modelo GGUF, navegador integrado, sin conexión |
| <a href="https://github.com/ggerganov/llama.cpp" target="_blank" rel="noopener">llama.cpp</a> | Motor C/C++ | Ejecuta cualquier GGUF, dependencias mínimas |
| <a href="https://gpt4all.io" target="_blank" rel="noopener">GPT4All</a> | Aplicación de escritorio | Solo CPU, no requiere GPU, código abierto |
| <a href="https://jan.ai" target="_blank" rel="noopener">Jan.ai</a> | Aplicación de escritorio | Enfocada en privacidad, alternativa a ChatGPT 100% local |
| <a href="https://github.com/LostRuins/koboldcpp" target="_blank" rel="noopener">KoboldCpp</a> | Ejecutable único | Optimizado para escritura creativa y GGUF |

---

## Modelos gratuitos principales (por uso semanal)

Datos de freellms.org, actualizados diariamente mediante supervisión de API.

<!-- BEGIN_TOP_MODELS -->
| Modelo | Proveedor | Contexto | Uso semanal |
|---|---|---|---|
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Crouton Alpha</a> | OpenRouter | 1M | 4.3T tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">NVIDIA: Nemotron 3 Ultra (gratuito)</a> | OpenRouter | 1M | 3.3T tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Super VL (gratuito)</a> | OpenRouter | 1M | 3.3T tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Dots Studio: Dots3-Note Preview (gratuito)</a> | OpenRouter | 512K | 737.6B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Tinsel Alpha</a> | OpenRouter | 1M | 685.8B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Lightning (gratuito)</a> | OpenRouter | 1M | 446.0B tokens |
| <a href="https://freellms.org/providers/groq" target="_blank" rel="noopener">GPT-OSS 120B</a> | Groq | 131K | 440.5B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Recursive: Flint 1.1 (gratuito)</a> | OpenRouter | 262K | 347.3B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">NVIDIA: Nemotron 3 Nano Omni (gratuito)</a> | OpenRouter | 256K | 216.8B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Recursive: Flint (gratuito)</a> | OpenRouter | 262K | 191.9B tokens |
<!-- END_TOP_MODELS -->

## El kit de este repositorio

Las tablas de arriba son solo la entrada. El repositorio también incluye archivos de datos y ejemplos ejecutables que funcionan con los endpoints gratuitos de esta lista:

| Recurso | Qué ofrece | Abrir |
|:---|:---|:---|
| 📊 Datos | `data/providers.json` y `data/models.json` — URL base, páginas de claves, tamaño de contexto, límites y marcas de verificación del catálogo de freellms.org | [`data/`](data/) |
| 🧩 Matriz de protocolos | Qué proveedores hablan Chat Completions, Responses, Gemini nativo o la API run de Cloudflare, y con qué modelo se probó cada fila | [`docs/compatibility.md`](docs/compatibility.md) |
| 🤖 Skill de agente | `skills/freellms/SKILL.md` — enseña a un asistente de IA a responder preguntas sobre LLM gratuitos con este repositorio | [`skills/freellms/SKILL.md`](skills/freellms/SKILL.md) |
| 🧱 Inicios de framework | Nueve guías para copiar: LangChain (Python y JS), LlamaIndex, LiteLLM, Pydantic AI, OpenAI Agents SDK, Vercel AI SDK, CrewAI, smolagents | [`code-examples/frameworks/`](code-examples/frameworks/README.md) |
| 🛠️ Aplicaciones de inicio | Seis apps Python de un solo archivo: mensajes de commit, revisión de código, notas de versión, extracción de JSON, resumen RSS, búsqueda en documentos | [`apps/`](apps/README.md) |
| 📝 Documentos del repositorio | Registro de cambios, guía de contribución, código de conducta y política de seguridad | [`CHANGELOG.md`](CHANGELOG.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) |

---

## Estructura del repositorio

```
freellms/
├── README.md                    ← Directorio completo de proveedores y ejemplos de código
├── README.zh-CN.md              ← Traducción al chino simplificado
├── README.zh-TW.md              ← Traducción al chino tradicional
├── README.ja.md                 ← Traducción al japonés
├── README.ko.md                 ← Traducción al coreano
├── README.es.md                 ← Traducción al español
├── README.la.md                 ← Traducción al latín
├── data/
│   ├── providers.json           ← Catálogo de proveedores (URL base, página de claves, nivel, protocolos)
│   └── models.json              ← Catálogo de modelos (contexto, límites, puntuación, verificación)
├── docs/
│   └── compatibility.md         ← Matriz de protocolos (Chat Completions, Responses, Gemini…)
├── skills/
│   └── freellms/SKILL.md        ← Skill de agente para preguntas sobre LLM gratuitos
├── code-examples/
│   ├── claude-code.md
│   ├── cursor.md
│   ├── codex.md
│   └── frameworks/              ← 9 inicios de framework (LangChain, LlamaIndex, LiteLLM…)
├── apps/                        ← 6 apps de inicio de un solo archivo (commit-msg, code-review…)
├── scripts/
│   └── validate_repo.py         ← Comprobaciones de consistencia del repositorio
├── assets/                      ← Recursos estáticos (marquesina de logos de proveedores)
├── .github/                     ← Plantillas Issue/PR, workflows y configuración de financiación
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
└── LICENSE                      ← MIT
```

> Para consultar el conjunto de datos estructurado completo, con 330 modelos y actualizaciones diarias, visita **<a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a>**.

---

## Preguntas frecuentes (FAQ)

### ¿Estas API son realmente gratuitas?

Sí: la lista separa los proveedores en **niveles gratuitos permanentes** y **créditos renovables** (consulta el [Directorio de proveedores](#directorio-de-proveedores)). Cada entrada indica exactamente qué se requiere —tarjeta de crédito, verificación telefónica o solo registro—, sin sorpresas al registrarte.

### ¿Necesito tarjeta de crédito?

La mayoría de los proveedores con nivel gratuito permanente **no** la requieren. Los que sí, están claramente marcados en la tabla del [Directorio de proveedores](#directorio-de-proveedores): busca la columna "Credit Card?" antes de registrarte.

### ¿Con qué frecuencia se actualizan los datos?

A diario. El directorio de proveedores, las URL base y los límites de tasa se actualizan automáticamente desde <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a>; consulta la insignia "Data refreshed daily" en la parte superior de esta página.

### ¿Con qué modelo debería empezar?

[Groq](https://console.groq.com/keys) suele ser la primera opción: sin tarjeta de crédito y nivel gratuito de 30 RPM. Para ver los modelos gratuitos más potentes en general, consulta [Mejores modelos gratuitos por proveedor](#mejores-modelos-gratuitos-por-proveedor) y [Modelos gratuitos principales (por uso semanal)](#modelos-gratuitos-principales-por-uso-semanal).

### ¿Puedo usar estas API con mis propias herramientas?

Sí: todos los proveedores exponen un **endpoint compatible con OpenAI**, así que cualquier herramienta que acepte `baseURL` + `apiKey` funciona. Consulta [Inicio rápido](#inicio-rápido--usa-cualquier-api-gratuita-en-30-segundos) y las configuraciones listas para Claude Code, Cursor, Codex y más en `code-examples/`.

### Encontré una nueva API gratuita. ¿Cómo la añado?

Abre una [incidencia de envío](https://github.com/freellms/awesome-freellm-apis/issues/new?template=submit_api.yml) o envía un PR siguiendo la guía de [Contribuir](#contribuir): se requiere un nivel gratuito real y un enlace de clave API que funcione.

---

## Proyectos relacionados

¿Buscas más recursos de LLM API gratuitas, herramientas de agentes de IA y pasarelas proxy de API? Aquí hay proyectos y directorios similares de código abierto dentro del ecosistema de API de IA gratuitas. Todos los enlaces siguientes apuntan al directorio unificado en <a href="https://freellms.org/" target="_blank" rel="noopener">freellms.org</a>.

| Proyecto | Palabras clave | Descripción |
|---|---|---|
| <a href="https://freellms.org/" target="_blank" rel="noopener">awesome-free-llm-apis</a> | free llm api, awesome free ai api, free large language model api | Lista curada de API de LLM gratuitas permanentes: límites de tasa, ventanas de contexto y configuraciones en un clic para 29 proveedores. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">free-llm-api-resources</a> | free llm api resources, free inference api, free ai api list | Directorio mantenido por la comunidad de recursos gratuitos de inferencia LLM accesibles vía API, con detalles de cuota y verificación. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">FreeLLMAPI</a> | freellm api, free openai compatible api, unified free llm endpoint | Un endpoint compatible con OpenAI que agrega 16+ proveedores gratuitos de LLM con ~1,7B de tokens/mes de inferencia gratuita. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">Awesome-LLM-Apps</a> | free ai agent, awesome llm apps, free ai tools | Colección de 200+ aplicaciones LLM y proyectos de agentes de IA de código abierto: asistentes, chatbots y flujos de automatización. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">Awesome AI Agents</a> | ai proxy, free ai agent gateway, autonomous agent api | Lista curada de frameworks, herramientas e investigación sobre agentes autónomos de IA, incluyendo orquestación de agentes y patrones de proxy de API. |

> **Nota:** <a href="https://freellms.org/" target="_blank" rel="noopener">freellms.org</a> integra todo lo anterior en un solo lugar: directorio de API gratuitas, herramientas de comparación, generador de configuraciones y datos de modelos actualizados a diario.

---

## Contribuir

¡Las contribuciones son bienvenidas!

- **Añadir un modelo gratuito que falte** — Abre una <a href="https://github.com/freellms/freellms/issues" target="_blank" rel="noopener">incidencia</a> o envía un PR
- **Corregir datos inexactos** — Los límites cambian y los proveedores actualizan sus planes. Aceptamos PR
- **Añadir un fragmento de configuración** — ¿Tienes una configuración para una herramienta no cubierta? Añádela a `code-examples/`

### Criterios de inclusión

Un modelo pertenece a esta lista si:
1. El proveedor ofrece explícitamente un **nivel gratuito** (no solo crédito de prueba)
2. La API es **públicamente accesible** (sin lista de espera, beta cerrada ni ingeniería inversa)
3. En el caso de créditos de prueba: están claramente indicados y valen al menos 1 USD

---

## Enlaces

- 🌐 **Sitio web**: <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a> — buscar, comparar, probar y generar configuraciones
- 🔑 **Directorio de claves API**: <a href="https://freellms.org/free-llm-api-keys" target="_blank" rel="noopener">freellms.org/free-llm-api-keys</a>
- ⚙️ **Generador de configuración**: <a href="https://freellms.org/config" target="_blank" rel="noopener">freellms.org/config</a>
- 📊 **Comparar modelos**: <a href="https://freellms.org/compare" target="_blank" rel="noopener">freellms.org/compare</a>

## Licencia

MIT © <a href="https://github.com/freellms" target="_blank" rel="noopener">freellms</a>

---

<p align="center">
  <sub>Última actualización: <!-- AUTO_LAST_UPDATED -->
2026-12-20
<!-- END_AUTO_LAST_UPDATED --></sub>
</p>
