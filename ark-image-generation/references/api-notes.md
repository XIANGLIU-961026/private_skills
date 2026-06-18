# Ark Seedream Image API Notes

## Defaults

- Base URL: `https://ark.cn-beijing.volces.com/api/v3`
- Endpoint path: `/images/generations`
- Default model: `doubao-seedream-3-0-t2i-250415`
- Credential environment variable order: `ARK_API_KEY`, then `AGENT_API_KEY`
- Optional local config: `~/.codex/apis.json`

The helper intentionally keeps model and endpoint configurable because Ark users may generate an endpoint id in the console rather than using a public model string.

When `~/.codex/apis.json` exists, the helper searches it recursively for common fields:

- `key`, `api_key`, `ark_api_key`, `agent_api_key`, `token`
- `seedream-model`, `seedream_model`, `model`, `endpoint_id`
- `seedream-url`, `seedream_url`, `url`, or a value containing `images/generations`

## Request Shape

The helper sends JSON shaped like:

```json
{
  "model": "doubao-seedream-3-0-t2i-250415",
  "prompt": "text prompt",
  "size": "1024x1024",
  "response_format": "url"
}
```

Optional fields such as `seed`, `guidance_scale`, `watermark`, or provider-specific options can be passed through `--extra-json`.

## Troubleshooting

- `Environment variable ... is not set`: set `ARK_API_KEY` or use `--api-key-env AGENT_API_KEY`.
- `401` or `403`: check the key, endpoint region, model authorization, and whether the Agent Plan has image-generation access.
- `404`: check `--base-url`, `--endpoint`, and model/endpoint id.
- `400`: rerun with `--dry-run` and compare the payload against the current Ark console docs; provider-specific fields can be moved into `--extra-json`.
- No downloadable image: inspect the printed JSON. The helper supports common `data[].url`, `data[].b64_json`, `image_url`, `url`, and `images[]` shapes.
