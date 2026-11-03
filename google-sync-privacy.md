---
layout: page
title: 数据同步隐私政策
permalink: /apps/dot-snapshot/privacy/
---

适用应用：**dot-snapshot（蜗牛咖啡馆数据同步）**。更新日期：2026年11月3日。

## 访问的信息与用途

本应用是维护者本人使用的本机同步工具。它读取 Google 账户邮箱以核对授权账户，读取指定 Drive 文件和工作簿的身份、类型、状态及同步所需内容，并通过 Google API 更新本人指定的工作簿、上传恢复包、核验结果及清理应用管理的旧文件。

同步内容来自本人本机保存的资料，包括投资持仓、交易和净值记录、策略指标、家庭资产负债表，以及用于恢复的业务数据。具体内容随本人选择的同步业务而定。访问 Google 数据仅用于完成这些明确功能。

## 存储与保留

OAuth 刷新令牌和客户端凭据保存在本人控制的电脑上；访问令牌用于与 Google 官方服务通信。凭据不会写入公开网页、公开源码或工作簿。

工作簿和恢复包保存在本人指定的 Google Drive 中，访问权限由本人通过 Google Drive 管理。本机业务记录、同步失败后的必要补传资料和云端文件按各自业务规则保留，直到本人删除或按配置更新。撤销 OAuth 授权不会自动删除已经同步的文件或本机业务记录。

## 分享与数据使用

本同步流程将资料传输至 Google，以完成本人请求的工作簿更新和文件保存；不出售 Google 用户数据，不将其用于广告，也不将其用于训练通用人工智能模型。本公开说明网站由 GitHub Pages 托管并通过 Cloudflare 提供访问，托管服务可能处理访问网站所需的网络请求信息；网站不接收私人工作簿内容、同步凭据或业务数据。

本应用对从 Google API 接收的信息的使用及向其他应用的传输，遵守 [Google API 服务用户数据政策](https://developers.google.com/terms/api-services-user-data-policy)，包括 Limited Use 要求。

## 撤销与删除

本人可在 [Google 账号的第三方连接](https://myaccount.google.com/connections)中撤销本应用访问。撤销后同步将停止，重新使用需要再次授权。

需要删除云端数据时，可直接在本人 Google Drive 中删除对应文件；需要删除本机凭据或业务资料时，在本人电脑上办理。删除业务资料前应自行确认是否仍需保留。

## 联系方式

有关隐私、访问或删除的问题，可通过 OAuth 授权页面所列的支持邮箱，或[站点问题反馈](https://github.com/FreelanceSnail/FreelanceSnail.github.io/issues)联系维护者。公开反馈中请勿包含凭据或私人财务信息。

[应用首页](/apps/dot-snapshot/) · [使用条款](/apps/dot-snapshot/terms/)
