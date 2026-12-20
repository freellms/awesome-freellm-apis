<p align="center">
  <h1 align="center">freellms</h1>
  <!-- AUTO_STATS -->
  <p align="center"><strong>29개 제공업체, 330개의 무료 LLM API</strong> — 무료 모델을 검색, 비교, 설정하세요.</p>
<!-- END_AUTO_STATS -->
</p>

<p align="center">
  <a href="https://freellms.org" target="_blank" rel="noopener"><strong>🌐 freellms.org 방문</strong></a> —
  <a href="https://freellms.org/models/" target="_blank" rel="noopener">모델 찾기</a> ·
  <a href="https://freellms.org/playground/" target="_blank" rel="noopener">플레이그라운드</a> ·
  <a href="https://freellms.org/config/" target="_blank" rel="noopener">설정 생성</a> ·
  <a href="https://freellms.org/free-llm-api-keys/" target="_blank" rel="noopener">API 키</a>
</p>

<p align="center">
  <img alt="Provider Logos" src="assets/provider-logos-marquee.svg" width="100%" />
</p>

  <!-- AUTO_UPDATE_BADGE -->
  <p align="center"><strong>🔄 <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a>에서 매일 자동 업데이트</strong> — 마지막 업데이트: 2026-12-20</p>
<!-- END_AUTO_UPDATE_BADGE -->

<p align="center">
  🌐 <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.es.md">Español</a> · <a href="README.la.md">Latine</a>
</p>

---

## 이 프로젝트가 필요한 이유

무료 LLM API를 찾기 위해 여러 GitHub README를 뒤지고, 여러 플랫폼에 가입하고, 어떤 모델이 아직 무료 티어를 제공하는지 추측해서는 안 됩니다.

이 저장소는 **구조화된 기계 판독 가능 무료 LLM API 디렉토리**입니다 — 속도 제한, 컨텍스트 윈도우, 원클릭 설정 스니펫, API 키 링크를 매일 업데이트합니다.

**이 저장소 + <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a>을 선택하는 이유:**

- ✅ **항상 최신** — 매일 자동 모니터링으로 업데이트, 2년 된 정적 목록이 아닙니다
- ✅ **신용카드 투명성** — 신용카드 필요, 전화 인증 필요, 완전 무료 제공업체를 명확히 표시
- ✅ **원클릭 설정** — Claude Code, Cursor, Codex, Aider 등 10개 이상 도구 지원
- ✅ **나란히 비교** — 컨텍스트 윈도우, 속도 제한, 멀티모달 지원을 즉시 비교

---

## 3단계로 시작하기

1. **제공업체 선택** — 아래 [Provider Directory](#provider-directory)를 보세요. **Groq**부터 시작하는 것을 추천（신용카드 불필요, 30 RPM 무료).
2. **API 키 발급** — 아래 [Quick Reference](#quick-reference--base-urls--api-keys)의 [Get Key →] 링크를 클릭해서 가입（대부분 이메일만 필요), 키를 복사. 1분도 안 걸립니다.
3. **코드에 붙여넣기** — base URL + model ID를 복사해서 아래 [빠른 시작](#빠른-시작--30초-만에-무료-api-사용하기) 예제에 붙여넣으세요.

도구 설정이 필요하세요? <a href="https://freellms.org/config/#claude-code" target="_blank" rel="noopener">Claude Code</a> · <a href="https://freellms.org/config/#cursor" target="_blank" rel="noopener">Cursor</a> · <a href="https://freellms.org/config/#codex" target="_blank" rel="noopener">Codex</a> · <a href="https://freellms.org/config/#openhuman" target="_blank" rel="noopener">OpenHuman</a> · <a href="https://freellms.org/config/#opencode" target="_blank" rel="noopener">OpenCode</a> · <a href="https://freellms.org/config/#openclaw" target="_blank" rel="noopener">OpenClaw</a> — <a href="https://freellms.org/config/" target="_blank" rel="noopener">freellms.org/config/</a>에서 원클릭 설정.



## 빠른 시작 — 30초 만에 무료 API 사용하기

**API를 처음 써보세요?** 가장 간단한 방법: <a href="https://console.groq.com/keys" target="_blank" rel="noopener">console.groq.com/keys</a>에 접속, 이메일만으로 가입（신용카드 불필요), 무료 키를 복사해서 아래 예제에 붙여넣으세요. 1분도 안 걸려 실행할 수 있습니다.

아래 모든 제공업체는 **OpenAI 호환 엔드포인트**를 제공합니다. `baseURL` + `apiKey`를 지원하는 모든 도구에서 작동합니다 — base URL과 키만 바꾸면 됩니다.

### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",  # 무료, 신용카드 불필요
    api_key="GROQ_API_KEY",                     # 발급: console.groq.com/keys
)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",            # 모델 목록은 아래 Best Models 표 참조
    messages=[{"role": "user", "content": "안녕하세요!"}],
)
print(response.choices[0].message.content)
# Groq 무료 한도: 30 RPM, 14,400 RPD — 개인 사용에 충분
```

### Codex CLI

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="your-groq-key"          # 발급: console.groq.com/keys
codex --model "llama-3.3-70b-versatile"
```

### Cursor

```
Settings → Models → Add Model
  Model name: llama-3.3-70b-versatile
  Base URL: https://api.groq.com/openai/v1
  API key: your-groq-key                       # 발급: console.groq.com/keys
```

### Claude Code

```bash
# Claude Code 는 Anthropic 호환 API 필요 — OpenRouter 사용
export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
export ANTHROPIC_AUTH_TOKEN="sk-or-v1-your-key"  # openrouter.ai/keys
export ANTHROPIC_API_KEY=""                       # 빈 값 필수
# 참고: OpenRouter Anthropic 모델은 $10 충전 필요 (1회)
```

### 다른 도구 사용하기

대부분의 AI 개발 도구는 커스텀 API 엔드포인트를 지원합니다. 무료 키를 받은 후:

- **Claude Code** — `ANTHROPIC_BASE_URL` + `ANTHROPIC_AUTH_TOKEN` 설정.<a href="https://freellms.org/config/#claude-code" target="_blank" rel="noopener">단계별 가이드 →</a>
- **Cursor** — Settings → Models → Add Model.<a href="https://freellms.org/config/#cursor" target="_blank" rel="noopener">단계별 가이드 →</a>
- **Codex CLI** — `OPENAI_BASE_URL` + `OPENAI_API_KEY` 설정.<a href="https://freellms.org/config/#codex" target="_blank" rel="noopener">단계별 가이드 →</a>
- **OpenHuman** — `config.toml` 편집.<a href="https://freellms.org/config/#openhuman" target="_blank" rel="noopener">단계별 가이드 →</a>
- **Aider** — `.aider.conf.yml` 편집.<a href="https://freellms.org/config/#aider" target="_blank" rel="noopener">단계별 가이드 →</a>
- **Cline**（VS Code）— API provider 설정.<a href="https://freellms.org/config/#cline" target="_blank" rel="noopener">단계별 가이드 →</a>
- **Open WebUI** — Settings → Connections.<a href="https://freellms.org/config/#open-webui" target="_blank" rel="noopener">단계별 가이드 →</a>

더 많은 즉시 사용 가능한 설정은 **<a href="https://freellms.org/config/" target="_blank" rel="noopener">freellms.org/config/</a>** 에서.

> **모든 제공업체의 Base URL 및 API 키 링크**는 아래 [Quick Reference](#quick-reference--base-urls--api-keys) 참조.


---

## 제공업체 디렉토리 & 인기 무료 모델

<!-- BEGIN_PERMANENT_FREE -->
| Provider | Free Models | Credit Card? | Max Context | Modalities | Get API Key |
|---|---|---|---|---|---|
| NVIDIA NIM | 85 | Phone verification | 1M | audio, embedding, image, reasoning, rerank, text, video, vision | <a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">→</a> |
| ModelScope | 35 | Registration | 1M | audio, image, reasoning, text, video, vision | <a href="https://modelscope.cn/my/myaccesstoken" target="_blank" rel="noopener">→</a> |
| Cloudflare Workers AI | 25 | No | 10M | code, image, reasoning, text, video | <a href="https://dash.cloudflare.com/profile/api-tokens" target="_blank" rel="noopener">→</a> |
| Google Gemini | 15 | No | 1M | audio, image, pdf, reasoning, text, video, vision | <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">→</a> |
| LLM7.io | 11 | No | 1M | audio, code, image, pdf, reasoning, text, video, vision | <a href="https://token.llm7.io" target="_blank" rel="noopener">→</a> |
| OVHcloud AI Endpoints | 8 | Registration | 262K | audio, code, image, reasoning, text, video | <a href="https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/" target="_blank" rel="noopener">→</a> |
| Groq | 9 | No | 262K | image, reasoning, text | <a href="https://console.groq.com/keys" target="_blank" rel="noopener">→</a> |
| Mistral AI | 10 | No | 256K | code, image, text | <a href="https://console.mistral.ai/api-keys" target="_blank" rel="noopener">→</a> |
| Cohere | 10 | No | 436K | image, text | <a href="https://dashboard.cohere.com/api-keys" target="_blank" rel="noopener">→</a> |
| Kilo Code | 16 | No | 1M | audio, code, image, reasoning, text, video | <a href="https://kilo.ai" target="_blank" rel="noopener">→</a> |
| Ollama Cloud | 2 | Registration | 1M | code, image, reasoning, text, video | <a href="https://ollama.com/settings/keys" target="_blank" rel="noopener">→</a> |
| OpenCode Zen | 20 | Registration | 1M | audio, reasoning, vision | <a href="https://opencode.ai/auth" target="_blank" rel="noopener">→</a> |
| Cerebras | 8 | No | 131K | image, reasoning, text | <a href="https://cloud.cerebras.ai/" target="_blank" rel="noopener">→</a> |
| Aion Labs | 4 | Registration | 131K | text | <a href="https://www.aionlabs.ai" target="_blank" rel="noopener">→</a> |
| Hugging Face | 7 | No | 131K | code, text | <a href="https://huggingface.co/settings/tokens" target="_blank" rel="noopener">→</a> |
| Agnes AI | 6 | Registration | 256K | image, text, video, vision | <a href="https://platform.agnes-ai.com/settings/apiKeys" target="_blank" rel="noopener">→</a> |
| Alibaba Cloud Model Studio | 5 | Registration | 1M | code, image, text | <a href="https://bailian.console.alibabacloud.com/?apiKey=1" target="_blank" rel="noopener">→</a> |
| Gonka Broker | 4 | No | 400K | image, pdf, reasoning, text, video | <a href="https://app.gonkabroker.com/signup" target="_blank" rel="noopener">→</a> |
| Z AI (Zhipu AI) | 4 | No | 200K | image, reasoning, text, video | <a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener">→</a> |
| SambaNova | 4 | Registration | 128K | image, reasoning, text | <a href="https://cloud.sambanova.ai/apis" target="_blank" rel="noopener">→</a> |
| SiliconFlow | 2 | Registration | 131K | text | <a href="https://cloud.siliconflow.cn/account/ak" target="_blank" rel="noopener">→</a> |
| xAI | 3 | Registration | 2M | text | <a href="https://console.x.ai" target="_blank" rel="noopener">→</a> |
| Chutes.ai | 2 | Registration | 131K | reasoning, text | <a href="https://chutes.ai/" target="_blank" rel="noopener">→</a> |
| Glhf.chat | 2 | Registration | 131K | text | <a href="https://glhf.chat/" target="_blank" rel="noopener">→</a> |
| AI21 Labs | 2 | Registration | 256K | text | <a href="https://studio.ai21.com/account/api-key" target="_blank" rel="noopener">→</a> |
| DeepSeek | 2 | Registration | 128K | text | <a href="https://platform.deepseek.com/api_keys" target="_blank" rel="noopener">→</a> |
| Nscale | 2 | Registration | 128K | text | <a href="https://console.nscale.com/" target="_blank" rel="noopener">→</a> |
| Nebius | 1 | Registration | 128K | text | <a href="https://studio.nebius.com/settings/api-keys" target="_blank" rel="noopener">→</a> |
<!-- END_PERMANENT_FREE -->

<!-- BEGIN_RENEWABLE -->
| Provider | Free Models | Credit Model | Max Context | Modalities | Get API Key |
|---|---|---|---|---|---|
| OpenRouter | 26 | Free tier + $10 topup → 1K RPD | 1M | audio, code, embeddings, image, reasoning, rerank, speech, text, video | <a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">→</a> |
<!-- END_RENEWABLE -->

## 빠른 참조 — Base URL 및 API 키

<!-- BEGIN_QUICK_REF -->
| Provider | Base URL | Get API Key | Credit Card? |
|---|---|---|---|
| NVIDIA NIM | `https://integrate.api.nvidia.com/v1` | <a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">Get Key →</a> | Phone verification |
| ModelScope | `https://api-inference.modelscope.cn/v1` | <a href="https://modelscope.cn/my/myaccesstoken" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Cloudflare Workers AI | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run` | <a href="https://dash.cloudflare.com/profile/api-tokens" target="_blank" rel="noopener">Get Key →</a> | No |
| OpenRouter | `https://openrouter.ai/api/v1` | <a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Google Gemini | `https://generativelanguage.googleapis.com/v1beta` | <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">Get Key →</a> | No |
| LLM7.io | `https://api.llm7.io/v1` | <a href="https://token.llm7.io" target="_blank" rel="noopener">Get Key →</a> | No |
| OVHcloud AI Endpoints | `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1` | <a href="https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Groq | `https://api.groq.com/openai/v1` | <a href="https://console.groq.com/keys" target="_blank" rel="noopener">Get Key →</a> | No |
| Mistral AI | `https://api.mistral.ai/v1` | <a href="https://console.mistral.ai/api-keys" target="_blank" rel="noopener">Get Key →</a> | No |
| Cohere | `https://api.cohere.com/v2` | <a href="https://dashboard.cohere.com/api-keys" target="_blank" rel="noopener">Get Key →</a> | No |
| Kilo Code | `https://api.kilo.ai/api/gateway` | <a href="https://kilo.ai" target="_blank" rel="noopener">Get Key →</a> | No |
| Ollama Cloud | `https://ollama.com/v1` | <a href="https://ollama.com/settings/keys" target="_blank" rel="noopener">Get Key →</a> | Registration |
| OpenCode Zen | `https://opencode.ai/zen/v1` | <a href="https://opencode.ai/auth" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Cerebras | `https://api.cerebras.ai/v1` | <a href="https://cloud.cerebras.ai/" target="_blank" rel="noopener">Get Key →</a> | No |
| Aion Labs | `https://api.aionlabs.ai/v1` | <a href="https://www.aionlabs.ai" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Hugging Face | `https://router.huggingface.co/v1` | <a href="https://huggingface.co/settings/tokens" target="_blank" rel="noopener">Get Key →</a> | No |
| Agnes AI | `https://apihub.agnes-ai.com/v1` | <a href="https://platform.agnes-ai.com/settings/apiKeys" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Alibaba Cloud Model Studio | `https://dashscope-intl.aliyuncs.com/compatible-mode/v1` | <a href="https://bailian.console.alibabacloud.com/?apiKey=1" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Gonka Broker | `https://proxy.gonkabroker.com/v1` | <a href="https://app.gonkabroker.com/signup" target="_blank" rel="noopener">Get Key →</a> | No |
| Z AI (Zhipu AI) | `https://open.bigmodel.cn/api/paas/v4` | <a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener">Get Key →</a> | No |
| SambaNova | `https://api.sambanova.ai/v1` | <a href="https://cloud.sambanova.ai/apis" target="_blank" rel="noopener">Get Key →</a> | Registration |
| SiliconFlow | `https://api.siliconflow.cn/v1` | <a href="https://cloud.siliconflow.cn/account/ak" target="_blank" rel="noopener">Get Key →</a> | Registration |
| xAI | `https://api.x.ai/v1` | <a href="https://console.x.ai" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Chutes.ai | `https://llm.chutes.ai/v1` | <a href="https://chutes.ai/" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Glhf.chat | `https://glhf.chat/api/openai/v1` | <a href="https://glhf.chat/" target="_blank" rel="noopener">Get Key →</a> | Registration |
| AI21 Labs | `https://api.ai21.com/studio/v1` | <a href="https://studio.ai21.com/account/api-key" target="_blank" rel="noopener">Get Key →</a> | Registration |
| DeepSeek | `https://api.deepseek.com/v1` | <a href="https://platform.deepseek.com/api_keys" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Nscale | `https://inference.api.nscale.com/v1` | <a href="https://console.nscale.com/" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Nebius | `https://api.studio.nebius.com/v1` | <a href="https://studio.nebius.com/settings/api-keys" target="_blank" rel="noopener">Get Key →</a> | Registration |
<!-- END_QUICK_REF -->

## 제공업체별 최고의 무료 모델

<!-- BEGIN_BEST_MODELS -->
| Provider | Best Free Model | Model ID | Max Context | Rate Limit |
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
| OpenRouter | Z.ai: GLM 5.3 (free) | `z-ai/glm-5.3:free` | 1M | 200 req/day (free tier) |
|  | Crouton Alpha | `stealth/crouton-alpha` | 1M | 200 req/day (free tier) |
|  | NVIDIA: Nemotron 3 Ultra (free) | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1M | 200 req/day (free tier) |
| Google Gemini | Gemini Helium | `gemini-helium` | 1M | Varies by model and account |
|  | Gemini 4 Hydrogen | `gemini-4-hydrogen` | 1M | Varies by model and account |
|  | Gemini 3.8 Flash | `gemini-3.8-flash` | 1M | See provider |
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
| Cerebras | <a href="https://freellms.org/models/cerebras/llama3-1-70b/" target="_blank" rel="noopener">Llama 3.1 70B</a> | `llama3.1-70b` | 131K | See provider |
|  | <a href="https://freellms.org/models/cerebras/gpt-oss-120b/" target="_blank" rel="noopener">gpt-oss-120b</a> | `gpt-oss-120b` | 131K | 5 RPM, 30K TPM, 1M TPD |
| Aion Labs | aion-labs-aion-3-0 | `aion-labs-aion-3-0` | 128K | 15 RPM, 20K TPD |
|  | aion-labs-aion-3-0-mini | `aion-labs-aion-3-0-mini` | 128K | 15 RPM, 20K TPD |
|  | aion-labs-aion-2-0 | `aion-labs-aion-2-0` | 128K | 15 RPM, 20K TPD |
| Hugging Face | <a href="https://freellms.org/models/hugging-face/meta-llama-3-1-8b-instruct/" target="_blank" rel="noopener">Meta-Llama-3.1-8B-Instruct</a> | `meta-llama/Llama-3.1-8B-Instruct` | 128K | Credit-metered |
|  | <a href="https://freellms.org/models/hugging-face/gemma-3-4b-it/" target="_blank" rel="noopener">gemma-3-4b-it</a> | `google/gemma-3-4b-it` | 131K | Credit-metered |
|  | <a href="https://freellms.org/models/hugging-face/qwen2-5-coder-7b-instruct/" target="_blank" rel="noopener">Qwen2.5-Coder-7B-Instruct</a> | `Qwen/Qwen2.5-Coder-7B-Instruct` | 131K | Credit-metered |
| Agnes AI | agnes-3.0-flash | `agnes-3.0-flash` | 256K | Dynamic (30 RPM) |
|  | agnes-2.5-flash | `agnes-2.5-flash` | 256K | Dynamic (30 RPM) |
|  | agnes-video-2.5-flash | `agnes-video-2.5-flash` | 4K | 2 RPM |
| Alibaba Cloud Model Studio | <a href="https://freellms.org/models/alibaba-cloud-model-studio/qwen3-max/" target="_blank" rel="noopener">Qwen3-Max</a> | `qwen3-max` | 128K | Tiered by region |
|  | <a href="https://freellms.org/models/alibaba-cloud-model-studio/qwen3-plus/" target="_blank" rel="noopener">Qwen3-Plus</a> | `qwen3-plus` | 1M | Tiered by region |
|  | <a href="https://freellms.org/models/alibaba-cloud-model-studio/qwen3-vl-plus/" target="_blank" rel="noopener">Qwen3-VL-Plus</a> | `qwen3-vl-plus` | 128K | Tiered by region |
| Gonka Broker | zai-org/GLM-5.3-Flash | `zai-org-glm-5-3-flash` | 400K | ~1M tokens/month (shared, varies by model) |
|  | deepseek-ai/DeepSeek-V4-Flash-0731 | `deepseek-ai-deepseek-v4-flash-0731` | 400K | ~1M tokens/month (shared, varies by model) |
|  | MiniMaxAI/MiniMax-M2.7 | `minimaxai-minimax-m2-7` | 200K | ~1M tokens/month (shared, varies by model) |
| Z AI (Zhipu AI) | <a href="https://freellms.org/models/z-ai-zhipu-ai/glm-4-7-flash/" target="_blank" rel="noopener">GLM-4.7-Flash</a> | `glm-4.7-flash` | 200K | 1 concurrent request |
|  | <a href="https://freellms.org/models/z-ai-zhipu-ai/glm-4-5-flash/" target="_blank" rel="noopener">GLM-4.5-Flash</a> | `glm-4.5-flash` | 128K | 1 concurrent request |
|  | <a href="https://freellms.org/models/z-ai-zhipu-ai/glm-4-6v-flash/" target="_blank" rel="noopener">GLM-4.6V-Flash</a> | `glm-4.6v-flash` | 128K | 1 concurrent request |
| SambaNova | <a href="https://freellms.org/models/sambanova/deepseek-v3-1/" target="_blank" rel="noopener">DeepSeek-V3.1</a> | `DeepSeek-V3.1` | 128K | 20 RPM, 20 RPD, 200K TPD |
|  | <a href="https://freellms.org/models/sambanova/deepseek-v3-2-preview/" target="_blank" rel="noopener">DeepSeek-V3.2 (Preview)</a> | `DeepSeek-V3.2` | 128K | 20 RPM, 20 RPD, 200K TPD |
|  | <a href="https://freellms.org/models/sambanova/minimax-m2-7/" target="_blank" rel="noopener">MiniMax-M2.7</a> | `MiniMax-M2.7` | 128K | 20 RPM, 20 RPD, 200K TPD |
| SiliconFlow | XingChenAGI/Xing4.0-29B | `xingchenagi-xing4-0-29b` | N/A | See provider |
|  | tencent/Hunyuan-MT-7B | `tencent-hunyuan-mt-7b` | N/A | See provider |
| xAI | <a href="https://freellms.org/models/xai/grok-4-3/" target="_blank" rel="noopener">grok-4.3</a> | `grok-4-3` | 1M | Credit-based |
|  | <a href="https://freellms.org/models/xai/grok-4-1-fast/" target="_blank" rel="noopener">grok-4.1-fast</a> | `grok-4-1-fast` | 2M | Credit-based |
|  | <a href="https://freellms.org/models/xai/grok-3-mini/" target="_blank" rel="noopener">grok-3-mini</a> | `grok-3-mini` | 131K | Credit-based |
| Chutes.ai | <a href="https://freellms.org/models/chutes-ai/deepseek-ai-deepseek-r1/" target="_blank" rel="noopener">DeepSeek-R1</a> | `deepseek-ai/DeepSeek-R1` | 131K | Community-powered, no hard cap |
|  | <a href="https://freellms.org/models/chutes-ai/meta-llama-meta-llama-3-1-70b-instruct/" target="_blank" rel="noopener">Llama 3.1 70B</a> | `meta-llama/Meta-Llama-3.1-70B-Instruct` | 131K | Community-powered, no hard cap |
| Glhf.chat | <a href="https://freellms.org/models/glhf-chat/meta-llama-meta-llama-3-1-70b-instruct-2/" target="_blank" rel="noopener">Llama 3.1 70B</a> | `meta-llama/Meta-Llama-3.1-70B-Instruct` | 131K | Unlimited for free models |
|  | <a href="https://freellms.org/models/glhf-chat/mistralai-mixtral-8x7b-instruct-v0-1/" target="_blank" rel="noopener">Mixtral 8x7B</a> | `mistralai/Mixtral-8x7B-Instruct-v0.1` | 32K | Unlimited for free models |
| AI21 Labs | <a href="https://freellms.org/models/ai21-labs/jamba-large-1-7/" target="_blank" rel="noopener">Jamba Large 1.7</a> | `jamba-large-1.7` | 256K | 200 RPM, 10 RPS |
|  | <a href="https://freellms.org/models/ai21-labs/jamba-mini-2/" target="_blank" rel="noopener">Jamba Mini 2</a> | `jamba-mini-2` | 256K | 200 RPM, 10 RPS |
| DeepSeek | <a href="https://freellms.org/models/deepseek/deepseek-chat-v3-2/" target="_blank" rel="noopener">deepseek-chat (V3.2)</a> | `deepseek-chat` | 128K | Dynamic |
|  | <a href="https://freellms.org/models/deepseek/deepseek-reasoner-r1/" target="_blank" rel="noopener">deepseek-reasoner (R1)</a> | `deepseek-reasoner` | 128K | Dynamic |
| Nscale | <a href="https://freellms.org/models/nscale/llama-3-3-70b-instruct/" target="_blank" rel="noopener">Llama-3.3-70B-Instruct</a> | `llama-3-3-70b-instruct` | 128K | Fair-use |
|  | <a href="https://freellms.org/models/nscale/deepseek-r1-distill-llama-70b/" target="_blank" rel="noopener">DeepSeek-R1-Distill-Llama-70B</a> | `deepseek-r1-distill-llama-70b` | 128K | Fair-use |
| Nebius | <a href="https://freellms.org/models/nebius/qwen3-235b-a22b/" target="_blank" rel="noopener">Qwen3-235B-A22B</a> | `Qwen/Qwen3-235B-A22B` | 128K | Tier-based |
<!-- END_BEST_MODELS -->



### 热门免费模型

<!-- BEGIN_TOP_MODELS -->
| Model | Provider | Context | Weekly Usage |
|---|---|---|---|
| <a href="https://freellms.org/providers/openrouter/" target="_blank" rel="noopener">Crouton Alpha</a> | OpenRouter | 1M | 4.3T tokens |
| <a href="https://freellms.org/providers/openrouter/" target="_blank" rel="noopener">NVIDIA: Nemotron 3 Ultra (free)</a> | OpenRouter | 1M | 3.3T tokens |
| <a href="https://freellms.org/providers/openrouter/" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Super VL (free)</a> | OpenRouter | 1M | 3.3T tokens |
| <a href="https://freellms.org/providers/openrouter/" target="_blank" rel="noopener">Dots Studio: Dots3-Note Preview (free)</a> | OpenRouter | 512K | 737.6B tokens |
| <a href="https://freellms.org/providers/openrouter/" target="_blank" rel="noopener">Tinsel Alpha</a> | OpenRouter | 1M | 685.8B tokens |
| <a href="https://freellms.org/providers/openrouter/" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Lightning (free)</a> | OpenRouter | 1M | 446.0B tokens |
| <a href="https://freellms.org/providers/groq/" target="_blank" rel="noopener">GPT-OSS 120B</a> | Groq | 131K | 440.5B tokens |
| <a href="https://freellms.org/providers/openrouter/" target="_blank" rel="noopener">Recursive: Flint 1.1 (free)</a> | OpenRouter | 262K | 347.3B tokens |
| <a href="https://freellms.org/providers/openrouter/" target="_blank" rel="noopener">NVIDIA: Nemotron 3 Nano Omni (free)</a> | OpenRouter | 256K | 216.8B tokens |
| <a href="https://freellms.org/providers/openrouter/" target="_blank" rel="noopener">Recursive: Flint (free)</a> | OpenRouter | 262K | 191.9B tokens |
<!-- END_TOP_MODELS -->

---

## 저장소 구조

```
freellms/
├── README.md              ← 전체 제공업체 디렉토리 및 코드 예제
├── README.zh-CN.md        ← 중국어 간체 번역
├── README.zh-TW.md        ← 중국어 번체 번역
├── README.ja.md           ← 일본어 번역
├── README.ko.md           ← 한국어 번역
├── README.es.md           ← 스페인어 번역
├── README.la.md           ← 라틴어 번역
├── code-examples/          ← 바로 사용 가능한 설정 스니펫
│   ├── claude-code.md
│   ├── cursor.md
│   └── codex.md
├── assets/                 ← 정적 에셋 (제공업체 로고 마퀴)
├── .github/                ← Issue/PR 템플릿 및 후원 설정
└── LICENSE                 ← MIT
```

> 330개 모델과 매일 업데이트되는 전체 구조화 데이터셋은 **<a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a>** 에서 확인하세요.

---

## 자주 묻는 질문 (FAQ)

### 이 API들은 정말 무료인가요?

네 — 이 목록은 제공업체를 **영구 무료 티어**와 **갱신 가능한 크레딧**으로 구분합니다([제공업체 디렉토리](#제공업체-디렉토리--인기-무료-모델) 참고). 각 항목에는 신용카드, 전화 인증, 또는 단순 가입 중 무엇이 필요한지 정확히 표시되어 있어 가입 시 예상치 못한 일이 없습니다.

### 신용카드가 필요한가요?

영구 무료 제공업체 대부분은 **필요하지 않습니다**. 필요한 곳은 [제공업체 디렉토리](#제공업체-디렉토리--인기-무료-모델) 표에 명확히 표시되어 있습니다 — 가입 전에 "Credit Card?" 열을 확인하세요.

### 데이터는 얼마나 자주 업데이트되나요?

매일 업데이트됩니다. 제공업체 디렉토리, Base URL, 속도 제한은 <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a> 에서 자동으로 갱신됩니다 — 이 페이지 상단의 "Data refreshed daily" 배지를 참고하세요.

### 어떤 모델로 시작해야 하나요?

[Groq](https://console.groq.com/keys) 이 보통 첫 선택입니다: 신용카드 없이 무료 티어 30 RPM. 전체적으로 가장 강력한 무료 모델은 [제공업체별 최고의 무료 모델](#제공업체별-최고의-무료-모델)을 참고하세요.

### 내 도구에서 이 API들을 쓸 수 있나요?

네 — 모든 제공업체가 **OpenAI 호환 엔드포인트**를 제공하므로 `baseURL` + `apiKey` 를 받는 도구라면 무엇이든 동작합니다. [빠른 시작](#빠른-시작--30초-만에-무료-api-사용하기)과 `code-examples/` 에 있는 Claude Code, Cursor, Codex 등용 설정을 참고하세요.

### 새로운 무료 API를 발견했습니다. 어떻게 추가하나요?

[등록 issue](https://github.com/freellms/awesome-freellm-apis/issues/new?template=submit_api.yml) 를 열거나 [기여하기](#기여하기) 가이드에 따라 PR 을 제출하세요 — 실제 무료 티어와 동작하는 API 키 링크가 필요합니다.

---

## 관련 프로젝트

더 많은 무료 LLM API 리소스, AI 에이전트 도구, API 프록시 게이트웨이를 찾으시나요? 아래는 무료 AI API 생태계의 유사한 오픈소스 프로젝트와 디렉토리입니다. 아래 링크는 모두 통합 디렉토리 <a href="https://freellms.org/" target="_blank" rel="noopener">freellms.org</a> 로 연결됩니다.

| 프로젝트 | 키워드 | 설명 |
|---|---|---|
| <a href="https://freellms.org/" target="_blank" rel="noopener">awesome-free-llm-apis</a> | free llm api, awesome free ai api, free large language model api | 영구 무료 LLM API 큐레이션 목록 — 29개 제공업체의 속도 제한, 컨텍스트 윈도우, 원클릭 설정. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">free-llm-api-resources</a> | free llm api resources, free inference api, free ai api list | API로 접근 가능한 무료 LLM 추론 리소스의 커뮤니티 관리 디렉토리 — 할당량 및 검증 정보 포함. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">FreeLLMAPI</a> | freellm api, free openai compatible api, unified free llm endpoint | 16개 이상의 무료 LLM 제공업체를 집약한 OpenAI 호환 엔드포인트 — 월 약 1.7B 토큰 무료 추론. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">Awesome-LLM-Apps</a> | free ai agent, awesome llm apps, free ai tools | 200개 이상의 오픈소스 LLM 앱 및 AI 에이전트 프로젝트 모음 — 어시스턴트, 챗봇, 자동화 워크플로. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">Awesome AI Agents</a> | ai proxy, free ai agent gateway, autonomous agent api | AI 자율 에이전트 프레임워크, 도구, 연구 큐레이션 — 에이전트 오케스트레이션 및 API 프록시 패턴. |

> **참고:** <a href="https://freellms.org/" target="_blank" rel="noopener">freellms.org</a> 는 위의 모든 것을 한곳에 모읍니다 — 무료 API 디렉토리, 비교 도구, 설정 생성기, 매일 업데이트되는 모델 데이터.

---

## 기여하기

기여를 환영합니다!

- **누락된 무료 모델 추가** — <a href="https://github.com/freellms/freellms/issues" target="_blank" rel="noopener">이슈</a> 또는 PR 제출
- **부정확한 데이터 수정** — 속도 제한은 변경되고 제공업체도 발전합니다. PR 환영
- **설정 스니펫 추가** — 사용 중인 도구의 설정 방법이 있다면 `code-examples/`에 추가

### 포함 기준

다음 조건을 충족하는 모델이 대상입니다:
1. 제공업체가 명시적으로 **무료 티어**를 제공 (단순 체험 크레딧이 아님)
2. API가 **공개적으로 접근 가능** (대기자 명단, 비공개 베타, 리버스 엔지니어링이 아님)
3. 체험 크레딧: 명확히 표시되고 최소 $1 상당

---

## 링크

- 🌐 **라이브 사이트**: <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a> — 검색, 비교, 플레이그라운드, 설정 생성
- 🔑 **API 키 디렉토리**: <a href="https://freellms.org/free-llm-api-keys/" target="_blank" rel="noopener">freellms.org/free-llm-api-keys/</a>
- ⚙️ **설정 생성기**: <a href="https://freellms.org/config/" target="_blank" rel="noopener">freellms.org/config/</a>
- 🎮 **플레이그라운드**: <a href="https://freellms.org/playground/" target="_blank" rel="noopener">freellms.org/playground/</a>
- 📊 **모델 비교**: <a href="https://freellms.org/compare/" target="_blank" rel="noopener">freellms.org/compare/</a>

## 라이선스

MIT © <a href="https://github.com/freellms" target="_blank" rel="noopener">freellms</a>

---

<p align="center">
  <sub>매일 자동 업데이트 · 마지막 업데이트: <!-- AUTO_LAST_UPDATED -->
2026-12-20
<!-- END_AUTO_LAST_UPDATED --></sub>
</p>
