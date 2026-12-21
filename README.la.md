<p align="center">
  <h1 align="center">freellms</h1>
  <!-- AUTO_STATS -->
  <p align="center"><strong>330 API LLM gratuitae ex XXIX praebitoribus</strong> — exempla gratuita celeriter invenire, comparare, atque configurare potes.</p>
<!-- END_AUTO_STATS -->
</p>

<p align="center">
  <a href="https://freellms.org" target="_blank" rel="noopener"><strong>🌐 freellms.org visita</strong></a> —
  <a href="https://freellms.org/models" target="_blank" rel="noopener">Modela explora</a> ·
  <a href="https://freellms.org/config" target="_blank" rel="noopener">Configuratorem</a> ·
  <a href="https://freellms.org/free-llm-api-keys" target="_blank" rel="noopener">Claves API</a>
</p>

<p align="center">
  <img alt="Insignia praebitorum" src="assets/provider-logos-marquee.svg" width="100%" />
</p>

<!-- AUTO_UPDATE_BADGE -->
  <p align="center"><strong>🔄 Data cotidie renovata ex <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a></strong> — Postrema renovatio: 2026-12-20</p>
<!-- END_AUTO_UPDATE_BADGE -->

<p align="center">
  🌐 <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.es.md">Español</a> · <strong>Latine</strong>
</p>

---

## Cur hoc proiectum exstat

API LLM gratuitam invenire non debet multos README GitHub legere, rationes apud multas suggestiones creare, aut coniectare quae modela adhuc usum gratuitum habeant.

Hoc repositorium est **index ordinatus et machinis legibilis** API LLM gratuitarum: limites celeritatis, amplitudines contextus, fragmenta configurationis, et nexus directi ad claves API. Cotidie renovatur.

**Cur hoc repositorium et <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a>:**

- ✅ **Semper recens** — data per inspectionem automatam cotidie renovata, non index staticus vetus
- ✅ **Perspicuitas chartarum creditarum** — clare ostendit qui praebitores chartam, probationem telephonicam, vel nihil requirant
- ✅ **Configurationes uno clic** — fragmenta parata pro Claude Code, Cursor, Codex, Aider, et pluribus instrumentis
- ✅ **Comparatio iuxta se** — contextus, limites celeritatis, et modalitates statim compara

---

## Quomodo uti — III gradus

1. **Praebitorem elige** — vide [Indicem praebitorum](#index-praebitorum). Incipe cum **Groq** (nulla charta creditoria, XXX RPM gratuita).
2. **Clavem API accipe** — preme quemlibet nexum [Clavem accipe →](#index-celer--url-bases-et-claves-api), rationem crea (plerumque epistula electronica sola sufficit), et clavem tuam exscribe. Minus quam minutum capit.
3. **Inserere** — URL basem et ID modeli exscribe, deinde in exempla [Initii celeris](#initium-celer--api-gratuita-intra-xxx-secundas-utere) infra insere.

Instrumentum singulare configurare vis? <a href="https://freellms.org/config/#claude-code" target="_blank" rel="noopener">Claude Code</a> · <a href="https://freellms.org/config/#cursor" target="_blank" rel="noopener">Cursor</a> · <a href="https://freellms.org/config/#codex" target="_blank" rel="noopener">Codex</a> · <a href="https://freellms.org/config/#openhuman" target="_blank" rel="noopener">OpenHuman</a> · <a href="https://freellms.org/config/#opencode" target="_blank" rel="noopener">OpenCode</a> · <a href="https://freellms.org/config/#openclaw" target="_blank" rel="noopener">OpenClaw</a> — configurationes uno clic in <a href="https://freellms.org/config" target="_blank" rel="noopener">freellms.org/config</a>.



## Initium celer — API gratuita intra XXX secundas utere

**Numquamne API usus es?** Facillima via est: ad <a href="https://console.groq.com/keys" target="_blank" rel="noopener">console.groq.com/keys</a> i, sola epistula electronica rationem crea (nulla charta creditoria), clavem gratuitam exscribe, et in quodlibet exemplum infra insere. Minus quam minuto operabitur.

Omnes praebitores infra **terminum cum OpenAI compatibilem** exhibent. Quodlibet instrumentum quod `baseURL` et `apiKey` accipit operatur: URL basem atque clavem tantum muta.
### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",  # gratuita, sine charta creditoria
    api_key="GROQ_API_KEY",                     # accipe in console.groq.com/keys
)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",            # vide tabulam optimorum modelorum infra
    messages=[{"role": "user", "content": "Salve!"}],
)
print(response.choices[0].message.content)
# Gradus gratuitus Groq: XXX RPM, XIV 400 RPD — largus ad usum personalem
```

### Codex CLI

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="clavis-tua-groq"        # accipe in console.groq.com/keys
codex --model "llama-3.3-70b-versatile"
```

### Cursor

```
Optiones → Modela → Modelum adde
  Nomen modeli: llama-3.3-70b-versatile
  URL basis: https://api.groq.com/openai/v1
  Clavis API: clavis-tua-groq                  # accipe in console.groq.com/keys
```

### Claude Code

```bash
# Claude Code API cum Anthropic compatibilem requirit; OpenRouter utere
export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
export ANTHROPIC_AUTH_TOKEN="sk-or-v1-your-key"  # openrouter.ai/keys
export ANTHROPIC_API_KEY=""                       # must be empty
# Nota: modela Anthropic OpenRouter munus unicum decem dollariorum requirunt
```

### Aliis instrumentis uteris?

Plurima instrumenta evolutionis IA terminos API proprios accipiunt. Ea ad quemvis praebitorem superiorem dirige, deinde clavem gratuitam accipe:

- **Claude Code** — pone `ANTHROPIC_BASE_URL` et `ANTHROPIC_AUTH_TOKEN`. <a href="https://freellms.org/config/#claude-code" target="_blank" rel="noopener">Gradatim →</a>
- **Cursor** — Optiones → Modela → Modelum adde. <a href="https://freellms.org/config/#cursor" target="_blank" rel="noopener">Gradatim →</a>
- **Codex CLI** — pone `OPENAI_BASE_URL` et `OPENAI_API_KEY`. <a href="https://freellms.org/config/#codex" target="_blank" rel="noopener">Gradatim →</a>
- **OpenHuman** — `config.toml` edita. <a href="https://freellms.org/config/#openhuman" target="_blank" rel="noopener">Gradatim →</a>
- **Aider** — `.aider.conf.yml` edita.
- **Cline** (VS Code) — optiones praebitoris API.
- **Open WebUI** — Optiones → Coniunctiones.

Plures configurationes paratae ad exscribendum in <a href="https://freellms.org/config" target="_blank" rel="noopener"><strong>freellms.org/config/</strong></a>.

> **Omnes praebitores, URL bases, et nexus clavium API** in [Indice celere](#index-celer--url-bases-et-claves-api) infra sunt.


---

## Index praebitorum

### ⚡ Gradus gratuiti perpetui

Hi praebitores **gradum gratuitum perpetuum** offerunt; plerique chartam creditoriam non requirunt.

<!-- BEGIN_PERMANENT_FREE -->
| Praebitor | Modela gratuita | Charta creditoria? | Contextus maximus | Modalitates | Clavem API accipe |
|---|---|---|---|---|---|
| NVIDIA NIM | 85 | Confirmatio telephonica | 1M | audio, embedding, image, reasoning, rerank, text, video, vision | <a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">→</a> |
| ModelScope | 35 | Adscriptio | 1M | audio, image, reasoning, text, video, vision | <a href="https://modelscope.cn/my/myaccesstoken" target="_blank" rel="noopener">→</a> |
| Cloudflare Workers AI | 25 | Non | 10M | code, image, reasoning, text, video | <a href="https://dash.cloudflare.com/profile/api-tokens" target="_blank" rel="noopener">→</a> |
| Google Gemini | 15 | Non | 1M | audio, image, pdf, reasoning, text, video, vision | <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">→</a> |
| LLM7.io | 11 | Non | 1M | audio, code, image, pdf, reasoning, text, video, vision | <a href="https://token.llm7.io" target="_blank" rel="noopener">→</a> |
| OVHcloud AI Endpoints | 8 | Adscriptio | 262K | audio, code, image, reasoning, text, video | <a href="https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/" target="_blank" rel="noopener">→</a> |
| Groq | 9 | Non | 262K | image, reasoning, text | <a href="https://console.groq.com/keys" target="_blank" rel="noopener">→</a> |
| Mistral AI | 10 | Non | 256K | code, image, text | <a href="https://console.mistral.ai/api-keys" target="_blank" rel="noopener">→</a> |
| Cohere | 10 | Non | 436K | image, text | <a href="https://dashboard.cohere.com/api-keys" target="_blank" rel="noopener">→</a> |
| Kilo Code | 16 | Non | 1M | audio, code, image, reasoning, text, video | <a href="https://kilo.ai" target="_blank" rel="noopener">→</a> |
| Ollama Cloud | 2 | Adscriptio | 1M | code, image, reasoning, text, video | <a href="https://ollama.com/settings/keys" target="_blank" rel="noopener">→</a> |
| OpenCode Zen | 20 | Adscriptio | 1M | audio, reasoning, vision | <a href="https://opencode.ai/auth" target="_blank" rel="noopener">→</a> |
| Cerebras | 8 | Non | 131K | image, reasoning, text | <a href="https://cloud.cerebras.ai/" target="_blank" rel="noopener">→</a> |
| Aion Labs | 4 | Adscriptio | 131K | text | <a href="https://www.aionlabs.ai" target="_blank" rel="noopener">→</a> |
| Hugging Face | 7 | Non | 131K | code, text | <a href="https://huggingface.co/settings/tokens" target="_blank" rel="noopener">→</a> |
| Agnes AI | 6 | Adscriptio | 256K | image, text, video, vision | <a href="https://platform.agnes-ai.com/settings/apiKeys" target="_blank" rel="noopener">→</a> |
| Alibaba Cloud Model Studio | 5 | Adscriptio | 1M | code, image, text | <a href="https://bailian.console.alibabacloud.com/?apiKey=1" target="_blank" rel="noopener">→</a> |
| Gonka Broker | 4 | Non | 400K | image, pdf, reasoning, text, video | <a href="https://app.gonkabroker.com/signup" target="_blank" rel="noopener">→</a> |
| Z AI (Zhipu AI) | 4 | Non | 200K | image, reasoning, text, video | <a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener">→</a> |
| SambaNova | 4 | Adscriptio | 128K | image, reasoning, text | <a href="https://cloud.sambanova.ai/apis" target="_blank" rel="noopener">→</a> |
| SiliconFlow | 2 | Adscriptio | 131K | text | <a href="https://cloud.siliconflow.cn/account/ak" target="_blank" rel="noopener">→</a> |
| xAI | 3 | Adscriptio | 2M | text | <a href="https://console.x.ai" target="_blank" rel="noopener">→</a> |
| Chutes.ai | 2 | Adscriptio | 131K | reasoning, text | <a href="https://chutes.ai/" target="_blank" rel="noopener">→</a> |
| Glhf.chat | 2 | Adscriptio | 131K | text | <a href="https://glhf.chat/" target="_blank" rel="noopener">→</a> |
| AI21 Labs | 2 | Adscriptio | 256K | text | <a href="https://studio.ai21.com/account/api-key" target="_blank" rel="noopener">→</a> |
| DeepSeek | 2 | Adscriptio | 128K | text | <a href="https://platform.deepseek.com/api_keys" target="_blank" rel="noopener">→</a> |
| Nscale | 2 | Adscriptio | 128K | text | <a href="https://console.nscale.com/" target="_blank" rel="noopener">→</a> |
| Nebius | 1 | Adscriptio | 128K | text | <a href="https://studio.nebius.com/settings/api-keys" target="_blank" rel="noopener">→</a> |
<!-- END_PERMANENT_FREE -->

### 💰 Credita renovabilia

Praebitores qui credita gratuita temporibus certis renovant.

<!-- BEGIN_RENEWABLE -->
| Praebitor | Modela gratuita | Modus crediti | Contextus maximus | Modalitates | Clavem API accipe |
|---|---|---|---|---|---|
| OpenRouter | 26 | Gradus gratuitus + $10 topup → 1K RPD | 1M | audio, code, embeddings, image, reasoning, rerank, speech, text, video | <a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">→</a> |
<!-- END_RENEWABLE -->

## Index celer — URL bases et claves API

<!-- BEGIN_QUICK_REF -->
| Praebitor | URL basis | Clavem API accipe | Charta creditoria? |
|---|---|---|---|
| NVIDIA NIM | `https://integrate.api.nvidia.com/v1` | <a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">Clavem accipe →</a> | Confirmatio telephonica |
| ModelScope | `https://api-inference.modelscope.cn/v1` | <a href="https://modelscope.cn/my/myaccesstoken" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| Cloudflare Workers AI | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run` | <a href="https://dash.cloudflare.com/profile/api-tokens" target="_blank" rel="noopener">Clavem accipe →</a> | Non |
| OpenRouter | `https://openrouter.ai/api/v1` | <a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| Google Gemini | `https://generativelanguage.googleapis.com/v1beta` | <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">Clavem accipe →</a> | Non |
| LLM7.io | `https://api.llm7.io/v1` | <a href="https://token.llm7.io" target="_blank" rel="noopener">Clavem accipe →</a> | Non |
| OVHcloud AI Endpoints | `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1` | <a href="https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| Groq | `https://api.groq.com/openai/v1` | <a href="https://console.groq.com/keys" target="_blank" rel="noopener">Clavem accipe →</a> | Non |
| Mistral AI | `https://api.mistral.ai/v1` | <a href="https://console.mistral.ai/api-keys" target="_blank" rel="noopener">Clavem accipe →</a> | Non |
| Cohere | `https://api.cohere.com/v2` | <a href="https://dashboard.cohere.com/api-keys" target="_blank" rel="noopener">Clavem accipe →</a> | Non |
| Kilo Code | `https://api.kilo.ai/api/gateway` | <a href="https://kilo.ai" target="_blank" rel="noopener">Clavem accipe →</a> | Non |
| Ollama Cloud | `https://ollama.com/v1` | <a href="https://ollama.com/settings/keys" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| OpenCode Zen | `https://opencode.ai/zen/v1` | <a href="https://opencode.ai/auth" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| Cerebras | `https://api.cerebras.ai/v1` | <a href="https://cloud.cerebras.ai/" target="_blank" rel="noopener">Clavem accipe →</a> | Non |
| Aion Labs | `https://api.aionlabs.ai/v1` | <a href="https://www.aionlabs.ai" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| Hugging Face | `https://router.huggingface.co/v1` | <a href="https://huggingface.co/settings/tokens" target="_blank" rel="noopener">Clavem accipe →</a> | Non |
| Agnes AI | `https://apihub.agnes-ai.com/v1` | <a href="https://platform.agnes-ai.com/settings/apiKeys" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| Alibaba Cloud Model Studio | `https://dashscope-intl.aliyuncs.com/compatible-mode/v1` | <a href="https://bailian.console.alibabacloud.com/?apiKey=1" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| Gonka Broker | `https://proxy.gonkabroker.com/v1` | <a href="https://app.gonkabroker.com/signup" target="_blank" rel="noopener">Clavem accipe →</a> | Non |
| Z AI (Zhipu AI) | `https://open.bigmodel.cn/api/paas/v4` | <a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener">Clavem accipe →</a> | Non |
| SambaNova | `https://api.sambanova.ai/v1` | <a href="https://cloud.sambanova.ai/apis" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| SiliconFlow | `https://api.siliconflow.cn/v1` | <a href="https://cloud.siliconflow.cn/account/ak" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| xAI | `https://api.x.ai/v1` | <a href="https://console.x.ai" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| Chutes.ai | `https://llm.chutes.ai/v1` | <a href="https://chutes.ai/" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| Glhf.chat | `https://glhf.chat/api/openai/v1` | <a href="https://glhf.chat/" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| AI21 Labs | `https://api.ai21.com/studio/v1` | <a href="https://studio.ai21.com/account/api-key" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| DeepSeek | `https://api.deepseek.com/v1` | <a href="https://platform.deepseek.com/api_keys" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| Nscale | `https://inference.api.nscale.com/v1` | <a href="https://console.nscale.com/" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
| Nebius | `https://api.studio.nebius.com/v1` | <a href="https://studio.nebius.com/settings/api-keys" target="_blank" rel="noopener">Clavem accipe →</a> | Adscriptio |
<!-- END_QUICK_REF -->

## Optima modela gratuita per praebitorem

<!-- BEGIN_BEST_MODELS -->
| Praebitor | Optimum modelum gratuitum | ID modeli | Contextus maximus | Limes celeritatis |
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
| OpenRouter | Z.ai: GLM 5.3 (gratuitum) | `z-ai/glm-5.3:free` | 1M | 200 req/day (free tier) |
|  | Crouton Alpha | `stealth/crouton-alpha` | 1M | 200 req/day (free tier) |
|  | NVIDIA: Nemotron 3 Ultra (gratuitum) | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1M | 200 req/day (free tier) |
| Google Gemini | Gemini Helium | `gemini-helium` | 1M | Varies by model and account |
|  | Gemini 4 Hydrogen | `gemini-4-hydrogen` | 1M | Varies by model and account |
|  | Gemini 3.8 Flash | `gemini-3.8-flash` | 1M | Vide praebitorem |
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
| Cerebras | <a href="https://freellms.org/models/cerebras/llama3-1-70b" target="_blank" rel="noopener">Llama 3.1 70B</a> | `llama3.1-70b` | 131K | Vide praebitorem |
|  | <a href="https://freellms.org/models/cerebras/gpt-oss-120b" target="_blank" rel="noopener">gpt-oss-120b</a> | `gpt-oss-120b` | 131K | 5 RPM, 30K TPM, 1M TPD |
| Aion Labs | aion-labs-aion-3-0 | `aion-labs-aion-3-0` | 128K | 15 RPM, 20K TPD |
|  | aion-labs-aion-3-0-mini | `aion-labs-aion-3-0-mini` | 128K | 15 RPM, 20K TPD |
|  | aion-labs-aion-2-0 | `aion-labs-aion-2-0` | 128K | 15 RPM, 20K TPD |
| Hugging Face | <a href="https://freellms.org/models/hugging-face/meta-llama-3-1-8b-instruct" target="_blank" rel="noopener">Meta-Llama-3.1-8B-Instruct</a> | `meta-llama/Llama-3.1-8B-Instruct` | 128K | Creditis mensuratum |
|  | <a href="https://freellms.org/models/hugging-face/gemma-3-4b-it" target="_blank" rel="noopener">gemma-3-4b-it</a> | `google/gemma-3-4b-it` | 131K | Creditis mensuratum |
|  | <a href="https://freellms.org/models/hugging-face/qwen2-5-coder-7b-instruct" target="_blank" rel="noopener">Qwen2.5-Coder-7B-Instruct</a> | `Qwen/Qwen2.5-Coder-7B-Instruct` | 131K | Creditis mensuratum |
| Agnes AI | agnes-3.0-flash | `agnes-3.0-flash` | 256K | Dynamic (30 RPM) |
|  | agnes-2.5-flash | `agnes-2.5-flash` | 256K | Dynamic (30 RPM) |
|  | agnes-video-2.5-flash | `agnes-video-2.5-flash` | 4K | 2 RPM |
| Alibaba Cloud Model Studio | Qwen3-Max | `qwen3-max` | 128K | Pro gradu et regione |
|  | Qwen3-Plus | `qwen3-plus` | 1M | Pro gradu et regione |
|  | Qwen3-VL-Plus | `qwen3-vl-plus` | 128K | Pro gradu et regione |
| Gonka Broker | zai-org/GLM-5.3-Flash | `zai-org-glm-5-3-flash` | 400K | ~1M tokens/month (shared, varies by model) |
|  | deepseek-ai/DeepSeek-V4-Flash-0731 | `deepseek-ai-deepseek-v4-flash-0731` | 400K | ~1M tokens/month (shared, varies by model) |
|  | MiniMaxAI/MiniMax-M2.7 | `minimaxai-minimax-m2-7` | 200K | ~1M tokens/month (shared, varies by model) |
| Z AI (Zhipu AI) | <a href="https://freellms.org/models/z-ai-zhipu-ai/glm-4-7-flash" target="_blank" rel="noopener">GLM-4.7-Flash</a> | `glm-4.7-flash` | 200K | 1 petitio simul |
|  | <a href="https://freellms.org/models/z-ai-zhipu-ai/glm-4-5-flash" target="_blank" rel="noopener">GLM-4.5-Flash</a> | `glm-4.5-flash` | 128K | 1 petitio simul |
|  | <a href="https://freellms.org/models/z-ai-zhipu-ai/glm-4-6v-flash" target="_blank" rel="noopener">GLM-4.6V-Flash</a> | `glm-4.6v-flash` | 128K | 1 petitio simul |
| SambaNova | <a href="https://freellms.org/models/sambanova/deepseek-v3-1" target="_blank" rel="noopener">DeepSeek-V3.1</a> | `DeepSeek-V3.1` | 128K | 20 RPM, 20 RPD, 200K TPD |
|  | <a href="https://freellms.org/models/sambanova/deepseek-v3-2-preview" target="_blank" rel="noopener">DeepSeek-V3.2 (Praevisum)</a> | `DeepSeek-V3.2` | 128K | 20 RPM, 20 RPD, 200K TPD |
|  | <a href="https://freellms.org/models/sambanova/minimax-m2-7" target="_blank" rel="noopener">MiniMax-M2.7</a> | `MiniMax-M2.7` | 128K | 20 RPM, 20 RPD, 200K TPD |
| SiliconFlow | XingChenAGI/Xing4.0-29B | `xingchenagi-xing4-0-29b` | N/A | Vide praebitorem |
|  | tencent/Hunyuan-MT-7B | `tencent-hunyuan-mt-7b` | N/A | Vide praebitorem |
| xAI | grok-4.3 | `grok-4-3` | 1M | Creditis fundatum |
|  | grok-4.1-fast | `grok-4-1-fast` | 2M | Creditis fundatum |
|  | grok-3-mini | `grok-3-mini` | 131K | Creditis fundatum |
| Chutes.ai | <a href="https://freellms.org/models/chutes-ai/deepseek-ai-deepseek-r1" target="_blank" rel="noopener">DeepSeek-R1</a> | `deepseek-ai/DeepSeek-R1` | 131K | Communitate sustentatum, sine limite duro |
|  | <a href="https://freellms.org/models/chutes-ai/meta-llama-meta-llama-3-1-70b-instruct" target="_blank" rel="noopener">Llama 3.1 70B</a> | `meta-llama/Meta-Llama-3.1-70B-Instruct` | 131K | Communitate sustentatum, sine limite duro |
| Glhf.chat | <a href="https://freellms.org/models/glhf-chat/meta-llama-meta-llama-3-1-70b-instruct-2" target="_blank" rel="noopener">Llama 3.1 70B</a> | `meta-llama/Meta-Llama-3.1-70B-Instruct` | 131K | Sine limite pro modelis gratuitis |
|  | <a href="https://freellms.org/models/glhf-chat/mistralai-mixtral-8x7b-instruct-v0-1" target="_blank" rel="noopener">Mixtral 8x7B</a> | `mistralai/Mixtral-8x7B-Instruct-v0.1` | 32K | Sine limite pro modelis gratuitis |
| AI21 Labs | Jamba Large 1.7 | `jamba-large-1.7` | 256K | 200 RPM, 10 RPS |
|  | Jamba Mini 2 | `jamba-mini-2` | 256K | 200 RPM, 10 RPS |
| DeepSeek | deepseek-chat (V3.2) | `deepseek-chat` | 128K | Dynamicum |
|  | deepseek-reasoner (R1) | `deepseek-reasoner` | 128K | Dynamicum |
| Nscale | Llama-3.3-70B-Instruct | `llama-3-3-70b-instruct` | 128K | Usus aequus |
|  | DeepSeek-R1-Distill-Llama-70B | `deepseek-r1-distill-llama-70b` | 128K | Usus aequus |
| Nebius | Qwen3-235B-A22B | `Qwen/Qwen3-235B-A22B` | 128K | Pro gradu |
<!-- END_BEST_MODELS -->



### 🖥️ Localia vel a se administrata (sine limite, privata, perpetuo gratuita)

| Instrumentum | Genus | Praecipua |
|---|---|---|
| <a href="https://ollama.com" target="_blank" rel="noopener">Ollama</a> | CLI + API | Plus quam 100 modela, acceleratio GPU, terminus cum OpenAI compatibilis |
| <a href="https://lmstudio.ai" target="_blank" rel="noopener">LM Studio</a> | GUI scriptorium | Quodlibet modelum GGUF, navigator internus, sine conexu |
| <a href="https://github.com/ggerganov/llama.cpp" target="_blank" rel="noopener">llama.cpp</a> | Machina C/C++ | Quodlibet GGUF exsequitur, paucis dependentis |
| <a href="https://gpt4all.io" target="_blank" rel="noopener">GPT4All</a> | Applicatio scriptorii | Solum CPU, GPU non requirit, fons apertus |
| <a href="https://jan.ai" target="_blank" rel="noopener">Jan.ai</a> | Applicatio scriptorii | Privatum, ChatGPT substitutum omnino locale |
| <a href="https://github.com/LostRuins/koboldcpp" target="_blank" rel="noopener">KoboldCpp</a> | Exsecutabile unum | Ad scripturam creativam et GGUF optimizatum |

---

## Praecipua modela gratuita (usu hebdomadali)

Data ex freellms.org, cotidie per inspectionem API renovata.

<!-- BEGIN_TOP_MODELS -->
| Modelum | Praebitor | Contextus | Usus hebdomadalis |
|---|---|---|---|
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Crouton Alpha</a> | OpenRouter | 1M | 4.3T tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">NVIDIA: Nemotron 3 Ultra (gratuitum)</a> | OpenRouter | 1M | 3.3T tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Super VL (gratuitum)</a> | OpenRouter | 1M | 3.3T tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Dots Studio: Dots3-Note Preview (gratuitum)</a> | OpenRouter | 512K | 737.6B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Tinsel Alpha</a> | OpenRouter | 1M | 685.8B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Lightning (gratuitum)</a> | OpenRouter | 1M | 446.0B tokens |
| <a href="https://freellms.org/providers/groq" target="_blank" rel="noopener">GPT-OSS 120B</a> | Groq | 131K | 440.5B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Recursive: Flint 1.1 (gratuitum)</a> | OpenRouter | 262K | 347.3B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">NVIDIA: Nemotron 3 Nano Omni (gratuitum)</a> | OpenRouter | 256K | 216.8B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Recursive: Flint (gratuitum)</a> | OpenRouter | 262K | 191.9B tokens |
<!-- END_TOP_MODELS -->

## Instrumenta repositorii

Tabulae supra solum ianua sunt. Repositorium etiam fasciculos datorum et exempla praebet quae cum API gratuita hic enumeratis laborant:

| Instrumentum | Quid praebet | Aperi |
|:---|:---|:---|
| 📊 Data | `data/providers.json` et `data/models.json` — URL bases, paginae clavis, magnitudo contextus, limites et notae verificationis ex indice freellms.org | [`data/`](data/) |
| 🧩 Matrix protocollorum | Qui praebitores Chat Completions, Responses, Gemini nativum aut API run Cloudflare adhibeant, et quo modelo quaeque series probata sit | [`docs/compatibility.md`](docs/compatibility.md) |
| 🤖 Scientia agentis | `skills/freellms/SKILL.md` — assistentem AI docet ut quaestionibus de LLM gratuitis ex hoc repositorio respondeat | [`skills/freellms/SKILL.md`](skills/freellms/SKILL.md) |
| 🧱 Initia framework | Novem duces: LangChain (Python et JS), LlamaIndex, LiteLLM, Pydantic AI, OpenAI Agents SDK, Vercel AI SDK, CrewAI, smolagents | [`code-examples/frameworks/`](code-examples/frameworks/README.md) |
| 🛠️ Applicationes | Sex applicationes Python singulis fasciculis: nuntii commit, recensio codicis, notae editionis, extractio JSON, digestio RSS, quaestio in documentis | [`apps/`](apps/README.md) |
| 📝 Documenta repositorii | Historia mutationum, dux conlationis, normae morum, politica securitatis | [`CHANGELOG.md`](CHANGELOG.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) |

---

## Structura repositorii

```
freellms/
├── README.md                    ← Index plenus praebitorum et exempla codicis
├── README.zh-CN.md              ← Translatio Sinica simplificata
├── README.zh-TW.md              ← Translatio Sinica traditionalis
├── README.ja.md                 ← Translatio Iaponica
├── README.ko.md                 ← Translatio Coreana
├── README.es.md                 ← Translatio Hispanica
├── README.la.md                 ← Translatio Latina
├── data/
│   ├── providers.json           ← Index praebitorum (URL basis, pagina clavis, gradus, protocola)
│   └── models.json              ← Index modelorum (contextus, limites, score, verificatio)
├── docs/
│   └── compatibility.md         ← Matrix protocollorum (Chat Completions, Responses, Gemini…)
├── skills/
│   └── freellms/SKILL.md        ← Scientia agentis pro quaestionibus de LLM gratuitis
├── code-examples/
│   ├── claude-code.md
│   ├── cursor.md
│   ├── codex.md
│   └── frameworks/              ← 9 initia framework (LangChain, LlamaIndex, LiteLLM…)
├── apps/                        ← 6 applicationes simplices (commit-msg, code-review…)
├── scripts/
│   └── validate_repo.py         ← Examinationes consistentiae repositorii
├── assets/                      ← Instrumenta statica (marquee logotyporum praebitorum)
├── .github/                     ← Formulae Issue/PR, workflow et configuratio fundationis
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
└── LICENSE                      ← MIT
```

> Pro indice structo pleno cum 330 modelis et renovationibus cotidianis, **<a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a>** visita.

---

## Quaestiones frequenter interrogatae (FAQ)

### Suntne hae API vere gratuitae?

Ita — index praebitores in **gradus gratuitos perpetuos** et **credita renovabilia** dividit (vide [Indicem praebitorum](#index-praebitorum)). Quodque elementum ostendit quid exacte requiratur — charta creditoria, probatio telephonica, vel sola adscriptio — ut nihil improvisi in adscriptione sit.

### Egone charta creditoria egeo?

Plerique praebitores perpetuo gratuiti ea **non** egent. Qui egent, clare in tabula [Indicis praebitorum](#index-praebitorum) notantur — ante adscriptionem columnam "Credit Card?" inspice.

### Quoties data renovantur?

Cotidianis vicibus. Index praebitorum, URL bases, et limites rati ex <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a> automatice renovantur — vide insigne "Data refreshed daily" in summo huius paginae.

### Quo modelum incipiam?

[Groq](https://console.groq.com/keys) plerumque prima electio est: nulla charta creditoria, gradus gratuitus XXX RPM. Ad optima modela gratuita omnino vide [Optima modela gratuita per praebitorem](#optima-modela-gratuita-per-praebitorem) et [Praecipua modela gratuita (usu hebdomadali)](#praecipua-modela-gratuita-usu-hebdomadali).

### Possumne his API cum instrumentis meis uti?

Ita — omnes praebitores **terminum cum OpenAI compatibilem** exhibent, ita quodlibet instrumentum quod `baseURL` + `apiKey` accipit operatur. Vide [Initium celer](#initium-celer--api-gratuita-intra-xxx-secundas-utere) et paratas configurationes pro Claude Code, Cursor, Codex, et aliis in `code-examples/`.

### Novam API gratuitam inveni. Quomodo eam addo?

Aperi [issue conlationis](https://github.com/freellms/awesome-freellm-apis/issues/new?template=submit_api.yml) vel PR mitte secundum ducem [Conlationes](#conlationes) — gradus gratuitus verus et nexus clavis API operans requiruntur.

---

## Incepta consociata

Plura subsidia LLM API gratuita, instrumenta agentium IA, et portas procuratorias API quaeris? Hic sunt similia incepta open-source et indices in oecosystemate API IA gratuitae. Omnes nexus infra ad indicem unitum <a href="https://freellms.org/" target="_blank" rel="noopener">freellms.org</a> ducunt.

| Inceptum | Claves | Descriptio |
|---|---|---|
| <a href="https://freellms.org/" target="_blank" rel="noopener">awesome-free-llm-apis</a> | free llm api, awesome free ai api, free large language model api | Index selectus API LLM perpetuo gratuitarum — limites rati, fenestrae contextus, et configurationes uno clic pro XXIX praebitoribus. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">free-llm-api-resources</a> | free llm api resources, free inference api, free ai api list | Index communitatis subsidiorum gratuitorum inference LLM per API accessibilium, cum quota et probatione. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">FreeLLMAPI</a> | freellm api, free openai compatible api, unified free llm endpoint | Terminus cum OpenAI compatibilis qui XVI+ praebitores LLM gratuitos congregat cum ~1.7B tokenorum/mense inference gratuitae. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">Awesome-LLM-Apps</a> | free ai agent, awesome llm apps, free ai tools | Collectio CC+ applicationum LLM open-source et inceptorum agentium IA — adiutores, chatbots, et fluxus automationis. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">Awesome AI Agents</a> | ai proxy, free ai agent gateway, autonomous agent api | Index selectus compagum, instrumentorum et investigationis agentium IA autonomorum — ordinationem agentium et exempla procuratoria API comprehendens. |

> **Nota:** <a href="https://freellms.org/" target="_blank" rel="noopener">freellms.org</a> omnia superiora in unum congregat — indicem API gratuitarum, instrumenta comparationis, generatorem configurationum, et data modelorum cotidie renovata.

---

## Conlationes

Conlationes libenter accipimus!

- **Modelum gratuitum omissum adde** — Aperi <a href="https://github.com/freellms/freellms/issues" target="_blank" rel="noopener">quaestionem</a> aut PR mitte
- **Data falsa corrige** — Limites mutantur et praebitores gradus suos mutant. PR gratae sunt
- **Fragmentum configurationis adde** — Configurationem operantem habes? Ad `code-examples/` adde

### Norma inclusionis

Modelum huic indice pertinet si:
1. Praebitor explicite **gradum gratuitum** offert (non solum creditum probationis)
2. API est **publice accessibilis** (sine indice exspectationis, beta clausa, aut inversione technica)
3. Pro creditis probationis: clare signata sunt et valorem minimum unius dollarii habent

---

## Nexus

- 🌐 **Situs**: <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a> — quaere, compara, experire et configura
- 🔑 **Index clavium API**: <a href="https://freellms.org/free-llm-api-keys" target="_blank" rel="noopener">freellms.org/free-llm-api-keys</a>
- ⚙️ **Configurator**: <a href="https://freellms.org/config" target="_blank" rel="noopener">freellms.org/config</a>
- 📊 **Modela compara**: <a href="https://freellms.org/compare" target="_blank" rel="noopener">freellms.org/compare</a>

## Licentia

MIT © <a href="https://github.com/freellms" target="_blank" rel="noopener">freellms</a>

---

<p align="center">
  <sub>Postrema renovatio: <!-- AUTO_LAST_UPDATED -->
2026-12-20
<!-- END_AUTO_LAST_UPDATED --></sub>
</p>
