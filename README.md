# DiPlay 0.2.23 博越 L 移植版（geely.2）

2023 款吉利博越 L（FX11 / 银河 OS 2.5.0 / Android 11 / 13.2 英寸竖屏）的 DiPlay 移植版。

- 包名：`com.shihab.diplay.geely23`
- 版本：`0.2.23-geely.2`（versionCode 44）
- 应用名：`DiPlay Boyue L` / `DiPlay 博越L`
- ABI：`arm64-v8a`
- 基线：上游 DiPlay `v0.2.23`
- 签名：与 `0.2.23-geely.1` 相同的发布密钥，可直接覆盖升级

## 下载

- [GitHub Release](https://github.com/v4yn8g4ykn-a11y/diplay-geely23-port/releases/tag/v0.2.23-geely.2)
  - APK：`DiPlay-0.2.23-geely.2-boyueL-arm64.apk`
  - 源码补丁、`INSTALL.md`、`SHA256SUMS.txt` 也在同一 Release 的资产中。
- [源码补丁](./port/DiPlay-0.2.23-geely.2-boyueL.patch)
- [安装、实车验证与风险说明](./INSTALL.md)

> 请只安装 Release 中由发布密钥签名的 APK；仓库 `ci-out/` 下的 CI 临时签名文件仅用于构建流程。

## 本版内容

- **无线 CarPlay 音乐自动暂停修复**：在检测到的吉利原厂 CarPlay 车机上，媒体键会话默认不再单独申请音频焦点，由音频 sink 作为唯一焦点持有者。这与旧 CoderLin99 0.2.12 fork 的行为一致。

- **博越 L 仪表盘（第二屏）CarPlay 地图**：为 1920x532 的 FX11 仪表屏新增 ECARX 三屏 / VHAL 叠加切换通道。`仪表盘上的CarPlay地图（实验性）` 设置启用后，DiPlay 会请求 1920x532 的第二路 CarPlay 流并投到仪表屏。设置中提供“恢复原厂仪表”按钮。

- 诊断报告新增 `geelyClusterRoute`、仪表屏构建标识、全部显示器列表和 FX11 切换通道状态，用于判断仪表屏尺寸或厂商切换接口。

## 构建与验证状态

- GitHub Actions 使用上游 v0.2.23 源码应用本补丁后构建 release APK；最终安装包在本机用发布密钥重新签名。发布密钥不属于源码仓库。
- **尚未在 2023 款博越 L / 银河 OS 2.5.0 实车上验证。** 本版音乐修复依据旧 0.2.12-geely.1 的行为和上游 #1384 现象；仪表地图通道依据社区项目 `limrbrown74-lab/cluster-projector` 在博越 L FX11 上的测量代码。
- 该移植基线的部分上游单元测试（音频时钟/缓冲相关测试与多语言字符串覆盖率测试）在当前环境下失败；这些测试未作为本版发布门槛。请在安装前阅读 [INSTALL.md](./INSTALL.md)，尤其是仪表切换的安全限制，并按其中的诊断步骤做实车确认。

## 不包含

- 旧 CoderLin99 0.2.12 fork 的 AR-HUD 转向箭头/路名投射、副屏识别探测、方向盘学习 UI、离线 GitHub 诊断页。
- Apple MFi 认证。运行身份仍来自公开的实验性预览包，仅限个人测试。
