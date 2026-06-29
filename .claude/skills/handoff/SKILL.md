---
name: handoff
description: 将当前对话压缩成一份交接文档，供另一个 agent 接手。
argument-hint: "下一次会话要用来做什么？"
disable-model-invocation: true
---

编写一份交接文档，总结当前对话，让一个新的 agent 能继续工作。保存到当前工作区的 `.scratch/handoffs/` 目录，目录不存在时先创建。

在文档中加入 “suggested skills” 小节，建议接手的 agent 应调用哪些 skill。

不要重复已经记录在其他产物里的内容（PRD、计划、ADR、issue、commit、diff）。用路径或 URL 引用它们。

删去所有敏感信息，例如 API key、密码或个人身份信息。

如果用户传入了参数，把它当作下一次会话的关注点说明，并据此调整文档。
