# Models — 模型配置详情

## 当前配置 (openclaw.json providers)

### metapi-relay (免费主力)
```json
{
  "custom-llm-metapi": {
    "baseUrl": "http://38.165.43.138:4000/v1",
    "apiKey": "new-proxy-token-12345678901234567890",
    "models": [
      {"id": "MiniMax-M2.7", "name": "MiniMax-M2.7"},
      {"id": "MiniMax-M2.5", "name": "MiniMax-M2.5"}
    ]
  }
}
```

### chengmo-relay (One API中转)
```json
{
  "custom-llm-chengmo": {
    "baseUrl": "http://38.165.43.138:3000/v1",
    "apiKey": "dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee",
    "models": [{"id": "gpt-5.4", "name": "GPT-5.4"}]
  }
}
```

## 上游状态
| 上游 | 状态 | 备注 |
|------|------|------|
| api.chengmo.cc.cd (公益站) | ❌ 403死亡 | 备用上游已断 |
| api.minimax.io (CP版) | ✅ 可用 | sk-cp- key |
| llm.hytriu.cn (海翠鸟) | ✅ 可用 | sk-xGkioqIKsJcj... |

## 心跳模型配置
```json
"agents": {
  "defaults": {
    "model": "metapi-relay/MiniMax-M2.7",
    "lightContext": true
  }
}
```
