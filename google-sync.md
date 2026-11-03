---
layout: page
title: 蜗牛咖啡馆数据同步
permalink: /apps/dot-snapshot/
---

**dot-snapshot** 是蜗牛咖啡馆维护者自用的数据同步工具，将本机已经确认的投资和家庭资产资料保存到本人指定的 Google 工作簿与 Drive 文件夹，便于跨设备查看和备份。

## 功能

- 更新投资持仓、净值历史、策略指标和家庭资产工作簿。
- 将已有业务数据的恢复包保存到指定的 Drive 文件夹，并按本人设置维护最新版本。
- 查询同步结果，在授权或网络故障恢复后补传已有操作。

应用只供维护者本人使用，由本机程序发起同步。此公开页面仅介绍应用，不展示私人账户、资产数据或工作簿入口。

## Google 授权

应用使用 Google OAuth 请求 Drive 权限，以读取目标文件信息、更新工作簿、上传恢复包，以及维护应用管理的旧文件。当前授权范围可以访问账户中的 Drive 文件；程序实际按本机配置限定目标，使用者应在授权前确认权限范围。

授权凭据保存在本人控制的电脑上，公开网站不接收授权凭据或业务数据。可以随时在 [Google 账号的第三方连接](https://myaccount.google.com/connections)中撤销访问。

[隐私政策](/apps/dot-snapshot/privacy/) · [使用条款](/apps/dot-snapshot/terms/)

如有问题，可通过 OAuth 授权页面所列的支持邮箱，或[站点问题反馈](https://github.com/FreelanceSnail/FreelanceSnail.github.io/issues)联系维护者。请勿在公开反馈中提供凭据、授权码或私人财务资料。
