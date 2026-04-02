# Lessons — 经验教训总结

## 格式与配置类
1. **base_url语义**：One API的base_url不带`/v1`，路由自动拼接；末尾有`/v1`导致双重路径
2. **OpenClaw apiKey位置**：必须写在`models.providers.{name}.apiKey`对象内，写在auth-profiles.json或env字段里不生效
3. **One API models格式**：models是逗号分隔字符串，model_mapping是空字符串，不是数组/对象
4. **OpenClaw merge模式**：自定义provider必须加`"mode":"merge"`，否则覆盖所有内置provider
5. **OpenClaw allowlist**：`agents.defaults.models`是白名单，不在里面的model会被拒绝
6. **Metapi account_tokens必须**：添加Metapi上游时，account_tokens表必须有对应记录，否则"No available channels"
7. **API格式验证优先**：调用未知API前先查字段类型定义，遇到"cannot unmmarshal"错误立即定位错误字段

## 操作习惯类
8. **自检验证**：重要任务完成后必须实际运行验证，不能只检查文件存在
9. **同一个坑不反复踩**：遇到格式错误先查文档再动手，不要失败后立即换方法重试
10. **PCEC不跳过**：日常任务不得因忙其他任务而跳过
11. **图片识别**：每次检查files[]，立即read，不跳过
12. **浏览器CDP模式**：操作已登录页面用`--cdp 9222`，不是`--session main`
13. **/stop立即停**：收到命令立即停，不发后续消息
14. **复杂工作先读SKILL**：任何复杂任务，先读对应SKILL.md再行动

## 系统运维类
15. **SSH Windows**：Windows上用Python paramiko做SSH，避免sshpass/plink不可用
16. **yum源问题**：CentOS 7已停止维护，yum源404，换Ubuntu更省心
17. **账号权限**：新部署系统第一个注册用户可能是普通权限，不是管理员
18. **浏览器自动化**：React/VNC等复杂Web界面自动化困难，需要用户手动配合
19. **会话历史**：存在agents/main/sessions/*.reset.*文件中，需要时可追溯

## 能力进化类
20. **主动识别能力候选**：每次任务失败或重复操作，自动提炼为可复用能力
21. **定时主动学习**：定期读新skill的SKILL.md，主动学习而不是等被问
22. **API格式验证优先**：调用未知API前先查字段类型定义
23. **Gateway操作必须先许可**：最高优先级规则
