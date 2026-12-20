<p align="center">
  <h1 align="center">freellms</h1>
  <!-- AUTO_STATS -->
  <p align="center"><strong>29プロバイダー、330の無料LLM API</strong> — 無料モデルを検索・比較・設定。</p>
<!-- END_AUTO_STATS -->
</p>

<p align="center">
  <a href="https://freellms.org" target="_blank" rel="noopener"><strong>🌐 freellms.org を見る</strong></a> —
  <a href="https://freellms.org/models/" target="_blank" rel="noopener">モデル一覧</a> ·
  <a href="https://freellms.org/playground/" target="_blank" rel="noopener">プレイグラウンド</a> ·
  <a href="https://freellms.org/config/" target="_blank" rel="noopener">設定生成</a> ·
  <a href="https://freellms.org/free-llm-api-keys/" target="_blank" rel="noopener">APIキー</a>
</p>

<p align="center">
  <img alt="Provider Logos" src="assets/provider-logos-marquee.svg" width="100%" />
</p>

  <!-- AUTO_UPDATE_BADGE -->
  <p align="center"><strong>🔄 <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a> から毎日自動更新</strong> — 最終更新: 2026-12-20</p>
<!-- END_AUTO_UPDATE_BADGE -->

<p align="center">
  🌐 <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.es.md">Español</a> · <a href="README.la.md">Latine</a>
</p>

---

## このプロジェクトの目的

無料のLLM APIを探すために、複数のGitHub READMEを読み漁ったり、いくつものプラットフォームに登録したり、どのモデルがまだ無料枠を提供しているか推測したりするのは非効率です。

このリポジトリは**構造化された機械可読な無料LLM APIディレクトリ**です — レート制限、コンテキストウィンドウ、ワンクリック設定スニペット、APIキー入手リンクをまとめ、毎日更新しています。

**このリポジトリ + <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a> を選ぶ理由：**

- ✅ **常に最新** — 毎日の自動モニタリングで更新、2年前の静的リストではありません
- ✅ **クレカ条件が明確** — クレジットカード要・電話認証要・完全無料が一目で分かります
- ✅ **ワンクリック設定** — Claude Code、Cursor、Codex、Aiderなど10以上のツールに対応
- ✅ **横並び比較** — コンテキストウィンドウ、レート制限、マルチモーダル対応を瞬時に比較

---

## 3ステップで始める

1. **プロバイダーを選ぶ** — 下の [Provider Directory](#provider-directory) を見てください。まずは **Groq** がおすすめ（クレカ不要、30 RPM 無料）。
2. **APIキーを取得** — 下の [Quick Reference](#quick-reference--base-urls--api-keys) の [Get Key →] リンクをクリックして登録（ほとんどの場合メールのみ）、キーをコピー。1分かかりません。
3. **コードに設定** — base URL + model ID をコピーして、下の [クイックスタート](#クイックスタート--30秒で無料apiを使う) の例に貼り付けるだけ。

ツールの設定は？<a href="https://freellms.org/config/#claude-code" target="_blank" rel="noopener">Claude Code</a> · <a href="https://freellms.org/config/#cursor" target="_blank" rel="noopener">Cursor</a> · <a href="https://freellms.org/config/#codex" target="_blank" rel="noopener">Codex</a> · <a href="https://freellms.org/config/#openhuman" target="_blank" rel="noopener">OpenHuman</a> · <a href="https://freellms.org/config/#opencode" target="_blank" rel="noopener">OpenCode</a> · <a href="https://freellms.org/config/#openclaw" target="_blank" rel="noopener">OpenClaw</a> — <a href="https://freellms.org/config/" target="_blank" rel="noopener">freellms.org/config/</a> でワンクリック設定。



## クイックスタート — 30秒で無料APIを使う

**APIを使ったことがない？** 一番簡単な方法: <a href="https://console.groq.com/keys" target="_blank" rel="noopener">console.groq.com/keys</a> にアクセスし、メールだけで登録（クレカ不要）、無料キーをコピーして、下の例に貼り付けるだけ。1分もかからず動き始めます。

以下の全プロバイダーが **OpenAI互換エンドポイント** を提供しています。`baseURL` + `apiKey` を受け付けるツールならすべて動作します — base URL とキーを入れ替えるだけです。

### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",  # 無料、クレカ不要
    api_key="GROQ_API_KEY",                     # 取得: console.groq.com/keys
)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",            # モデル一覧は下記 Best Models 表
    messages=[{"role": "user", "content": "こんにちは！"}],
)
print(response.choices[0].message.content)
# Groq 無料枠: 30 RPM, 14,400 RPD — 個人利用に十分
```

### Codex CLI

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="your-groq-key"          # 取得: console.groq.com/keys
codex --model "llama-3.3-70b-versatile"
```

### Cursor

```
Settings → Models → Add Model
  Model name: llama-3.3-70b-versatile
  Base URL: https://api.groq.com/openai/v1
  API key: your-groq-key                       # 取得: console.groq.com/keys
```

### Claude Code

```bash
# Claude Code は Anthropic 互換 API が必要 — OpenRouter を使用
export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
export ANTHROPIC_AUTH_TOKEN="sk-or-v1-your-key"  # openrouter.ai/keys
export ANTHROPIC_API_KEY=""                       # 空にする必要あり
# 注意: OpenRouter の Anthropic モデルは $10 のチャージが必要（一回のみ）
```

### 他のツールを使う？

ほとんどのAI開発ツールはカスタムAPIエンドポイントに対応しています。無料キーを取得したら：

- **Claude Code** — `ANTHROPIC_BASE_URL` + `ANTHROPIC_AUTH_TOKEN` を設定。<a href="https://freellms.org/config/#claude-code" target="_blank" rel="noopener">ステップバイステップ →</a>
- **Cursor** — Settings → Models → Add Model。<a href="https://freellms.org/config/#cursor" target="_blank" rel="noopener">ステップバイステップ →</a>
- **Codex CLI** — `OPENAI_BASE_URL` + `OPENAI_API_KEY` を設定。<a href="https://freellms.org/config/#codex" target="_blank" rel="noopener">ステップバイステップ →</a>
- **OpenHuman** — `config.toml` を編集。<a href="https://freellms.org/config/#openhuman" target="_blank" rel="noopener">ステップバイステップ →</a>
- **Aider** — `.aider.conf.yml` を編集。<a href="https://freellms.org/config/#aider" target="_blank" rel="noopener">ステップバイステップ →</a>
- **Cline**（VS Code）— API provider 設定。<a href="https://freellms.org/config/#cline" target="_blank" rel="noopener">ステップバイステップ →</a>
- **Open WebUI** — Settings → Connections。<a href="https://freellms.org/config/#open-webui" target="_blank" rel="noopener">ステップバイステップ →</a>

さらに多くの即用設定は **<a href="https://freellms.org/config/" target="_blank" rel="noopener">freellms.org/config/</a>** で。

> **全プロバイダーの Base URL と APIキーリンク** は下記 [Quick Reference](#quick-reference--base-urls--api-keys) 参照。


---

## プロバイダーディレクトリ & 人気の無料モデル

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

## クイックリファレンス — Base URL と APIキー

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

## プロバイダー別ベスト無料モデル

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

## リポジトリ構成

```
freellms/
├── README.md              ← 完全なプロバイダーディレクトリとコード例
├── README.zh-CN.md        ← 簡体字中国語訳
├── README.zh-TW.md        ← 繁体字中国語訳
├── README.ja.md           ← 日本語訳
├── README.ko.md           ← 韓国語訳
├── README.es.md           ← スペイン語訳
├── README.la.md           ← ラテン語訳
├── code-examples/          ← すぐに使える設定スニペット
│   ├── claude-code.md
│   ├── cursor.md
│   └── codex.md
├── assets/                 ← 静的アセット（プロバイダーロゴのマーキー）
├── .github/                ← Issue/PRテンプレートとスポンサー設定
└── LICENSE                 ← MIT
```

> 330 モデルを収録し毎日更新される完全な構造化データセットは、**<a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a>** でご覧ください。

---

## よくある質問（FAQ）

### これらの API は本当に無料ですか？

はい。このリストはプロバイダーを**永久無料枠**と**更新可能なクレジット**に分けています（[プロバイダーディレクトリ](#プロバイダーディレクトリ--人気の無料モデル)を参照）。各エントリには、クレジットカード・電話認証・登録のみのいずれが必要かが明記されているので、登録時の予想外はありません。

### クレジットカードは必要ですか？

永久無料のほとんどのプロバイダーでは**不要**です。必要な場合は[プロバイダーディレクトリ](#プロバイダーディレクトリ--人気の無料モデル)の表で明確に示されています。登録前に「Credit Card?」列を確認してください。

### データはどのくらいの頻度で更新されますか？

毎日です。プロバイダーディレクトリ、Base URL、レート制限は <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a> から自動的に更新されます。このページ上部の「Data refreshed daily」バッジをご覧ください。

### どのモデルから始めるべきですか？

[Groq](https://console.groq.com/keys) が通常最初の選択肢です。クレジットカード不要で、無料枠は 30 RPM。全体で最強の無料モデルは[プロバイダー別ベスト無料モデル](#プロバイダー別ベスト無料モデル)をご覧ください。

### 自分のツールでこれらの API を使えますか？

はい。すべてのプロバイダーが **OpenAI 互換エンドポイント**を公開しているので、`baseURL` + `apiKey` を受け付けるツールなら何でも動作します。[クイックスタート](#クイックスタート--30秒で無料apiを使う)と、`code-examples/` にある Claude Code・Cursor・Codex などの既成設定をご覧ください。

### 新しい無料 API を見つけました。追加するには？

[登録用 issue](https://github.com/freellms/awesome-freellm-apis/issues/new?template=submit_api.yml) を開くか、[コントリビューション](#コントリビューション)ガイドに従って PR を送ってください。本物の無料枠と動作する API キーリンクが必要です。

---

## 関連プロジェクト

無料 LLM API リソース、AI エージェントツール、API プロキシゲートウェイをお探しですか？以下は無料 AI API エコシステム内の類似するオープンソースプロジェクトとディレクトリです。下記のリンクはすべて統合ディレクトリ <a href="https://freellms.org/" target="_blank" rel="noopener">freellms.org</a> を指しています。

| プロジェクト | キーワード | 説明 |
|---|---|---|
| <a href="https://freellms.org/" target="_blank" rel="noopener">awesome-free-llm-apis</a> | free llm api, awesome free ai api, free large language model api | 永久無料の LLM API の厳選リスト — 29 プロバイダーのレート制限、コンテキストウィンドウ、ワンクリック設定を掲載。 |
| <a href="https://freellms.org/" target="_blank" rel="noopener">free-llm-api-resources</a> | free llm api resources, free inference api, free ai api list | API でアクセスできる無料 LLM 推論リソースのコミュニティ管理ディレクトリ。クォータと認証情報付き。 |
| <a href="https://freellms.org/" target="_blank" rel="noopener">FreeLLMAPI</a> | freellm api, free openai compatible api, unified free llm endpoint | 16+ の無料 LLM プロバイダーを集約した OpenAI 互換エンドポイント。月約 1.7B トークンの無料推論。 |
| <a href="https://freellms.org/" target="_blank" rel="noopener">Awesome-LLM-Apps</a> | free ai agent, awesome llm apps, free ai tools | 200+ のオープンソース LLM アプリと AI エージェントプロジェクトのコレクション — アシスタント、チャットボット、自動化ワークフロー。 |
| <a href="https://freellms.org/" target="_blank" rel="noopener">Awesome AI Agents</a> | ai proxy, free ai agent gateway, autonomous agent api | AI 自律エージェントのフレームワーク、ツール、研究の厳選リスト — エージェントオーケストレーションと API プロキシパターンを網羅。 |

> **注：** <a href="https://freellms.org/" target="_blank" rel="noopener">freellms.org</a> は上記すべてを一つに集約しています — 無料 API ディレクトリ、比較ツール、設定ジェネレーター、毎日更新されるモデルデータ。

---

## コントリビューション

貢献を歓迎します！

- **不足している無料モデルの追加** — <a href="https://github.com/freellms/freellms/issues" target="_blank" rel="noopener">issue</a> または PR を提出
- **不正確なデータの修正** — レート制限は変更され、プロバイダーも進化します。PR歓迎
- **設定スニペットの追加** — お使いのツールの設定方法があれば `code-examples/` に追加

### 収録基準

以下の条件を満たすモデルが対象です：
1. プロバイダーが明示的に**無料枠**を提供している（単なるトライアルクレジットではない）
2. APIが**公開アクセス可能**（待機リスト、クローズドベータ、リバースエンジニアリングではない）
3. トライアルクレジット：明示的に表示され、最低$1相当

---

## リンク

- 🌐 **ライブサイト**: <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a> — 検索、比較、プレイグラウンド、設定生成
- 🔑 **APIキーディレクトリ**: <a href="https://freellms.org/free-llm-api-keys/" target="_blank" rel="noopener">freellms.org/free-llm-api-keys/</a>
- ⚙️ **設定ジェネレーター**: <a href="https://freellms.org/config/" target="_blank" rel="noopener">freellms.org/config/</a>
- 🎮 **プレイグラウンド**: <a href="https://freellms.org/playground/" target="_blank" rel="noopener">freellms.org/playground/</a>
- 📊 **モデル比較**: <a href="https://freellms.org/compare/" target="_blank" rel="noopener">freellms.org/compare/</a>

## ライセンス

MIT © <a href="https://github.com/freellms" target="_blank" rel="noopener">freellms</a>

---

<p align="center">
  <sub>毎日自動更新 · 最終更新: <!-- AUTO_LAST_UPDATED -->
2026-12-20
<!-- END_AUTO_LAST_UPDATED --></sub>
</p>
