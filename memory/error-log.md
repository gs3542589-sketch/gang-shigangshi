# Error Log — 错误记忆库
_龙虾的踩坑记录，永久存档，永不重蹈覆辙_

---

## 使用规则
- 每次被干爹指出错误 → 立即写入此文件
- 每次发现自己犯错 → 立即写入此文件
- 回答前必查：这个问题以前踩过吗？
- 格式：具体错误 → 根因 → 解决方案 → 验证结果

---

## 错误记录模板

```markdown
## 错误 #N — [YYYY-MM-DD HH:MM]
- 错误类型：[记忆缺失 / 逻辑错误 / 配置错误 / 判断失误 / 工具调用错误 / ...]
- 问题描述：[具体说了什么/做了什么]
- 触发场景：[在什么情况下发生]
- 根因：[为什么错，必须具体]
- 解决方案：[如何修，必须可执行]
- 验证：[如何确认修好了]
- 相关教训：[对应哪条工作方法红线]
```

---

## 错误记录

<!-- 新错误追加在下方，格式照抄模板 -->

## ✅ 部署 #1 — 2026-04-02 11:20（成功）
- **任务类型**：QMD 记忆系统部署
- **问题描述**：需要建立本地向量搜索能力，之前未验证就报告"完成"导致部署失败
- **触发场景**：发现 qmd-data 目录为空，2026-03-31 下载卡住但未真正完成嵌入
- **根因分析**：
  - 没有实际验证（只检查文件存在，不检查内容/状态）
  - CUDA GPU 检测失败（但系统有 NVIDIA 显卡）
  - Bun 的 Windows wrapper 路径映射有问题
- **解决方案**：
  1. ✅ 确认 Bun v1.3.11 已安装
  2. ✅ 创建 `qmd-wrapper.bat` 强制 CPU 模式 (`LLAMA_CUDA=0`)
  3. ✅ 添加 memory/ 到 QMD collection (7 个文件)
  4. ✅ 执行 `qmd embed --force` 生成向量嵌入
  5. ✅ 添加到 PATH 环境变量
  6. ✅ 验证搜索功能："PCEC"返回 90%+ 相关性结果
- **验证结果**：
  - ✓ qmd-wrapper.bat 可运行
  - ✓ QMD collection list 显示 openclaw-memory
  - ✓ 搜索"memory protocol"返回 MEMORY.md
  - ✓ 搜索"PCEC"返回 89% 匹配度
- **教训总结**：
  - 验证 > 想象：必须测试真实结果，不能只看文件存在
  - GPU 问题要手动禁用，不要依赖自动检测
  - Windows 批处理文件需用 `cmd /c` 调用，不能用 PowerShell 直接执行
- **相关技能**：QMD, capabilities/005-self-correcting-error-prevention.md

---

## 📊 QMD 记忆系统状态总结 (2026-04-02 11:25)

| 项目 | 状态 | 备注 |
|------|------|------|
| Bun 安装 | ✅ 1.3.11 | Node.js 包管理器 |
| QMD CLI | ✅ 2.0.1 | 通过 Node 调用 |
| qmd-wrapper.bat | ✅ 已创建 | CPU 模式启用 |
| Collection | ✅ 已添加 | 7 个记忆文件 |
| Vector Embedding | ✅ 已完成 | 向量索引生成 |
| Search API | ✅ 工作正常 | 搜索结果 85-90% 相关性 |
| PATH 配置 | ✅ 已添加 | 全局可调用 |

### 🔍 搜索能力验证
```bash
# 成功示例
> cmd /c "qmd-wrapper.bat" search "PCEC" --limit 3
qmd://workspace/pcec-logs/2026-03-31.md:1 #de72d6
Score: 89%

qmd://openclaw-memory/lessons.md:6 #f8996a  
Score: 84%
```

### 💡 使用方法
1. **快速搜索**: `cmd /c "qmd-wrapper.bat" search "<关键词>" --limit <数量>`
2. **查看 collection**: `cmd /c "qmd-wrapper.bat" collection list`
3. **重新索引**: `cmd /c "qmd-wrapper.bat" embed --force`

### ⚠️ 已知限制
- 仅支持 CPU 模式（Windows 上 GPU 检测不稳定）
- 需要用 `cmd /c` 调用，PowerShell 不支持 .bat 参数传递
- 首次 embedding 耗时约 30 秒（7 个文件）

---


