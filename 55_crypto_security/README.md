# 55 — 现代密码学与认证加密 (Ed25519 / ChaCha20-Poly1305 / HMAC)

演示 Xu 标准库密码学原语的端到端安全信封流程：

- `#crypto/ed25519`：基于 32 字节种子的确定性密钥派生、消息签名、合法验签与篡改拒绝
- `#crypto/chacha20poly1305`：96-bit Nonce AEAD 与 192-bit Nonce `XChaCha20-Poly1305` 带附加认证数据（AAD）的密封/解封与防篡改校验
- `#crypto/hmac` + `#crypto/sha256`：常量时间比较（`hmac.equal`）的消息认证码校验

## 运行

```sh
make run EXAMPLE=55_crypto_security
```
