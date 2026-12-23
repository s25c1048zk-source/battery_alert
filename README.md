# battery_alert

## 概要

バッテリー残量に応じて警告を通知するROS 2パッケージです。
受信したバッテリー残量をもとに警告レベルを判定します。
前回と同じ警告レベルの場合は通知を行わず、
警告レベルが変化した場合のみ通知します。

## 動作環境

- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3.12

## 使用するパッケージ

- `rclpy`
- `std_msgs`

## ノード

### `battery_monitor`

バッテリー残量を受信し、残量に応じて警告レベルを判定するノードです。
初回の受信時と警告レベルが変化したときに判定結果を送信します。

## トピック

| トピック名 | メッセージ型 | 通信方向 | 内容 |
|---|---|---|---|
| `/battery_level` | `std_msgs/msg/Int32` | 受信 | バッテリー残量（%） |
| `/battery_alert` | `std_msgs/msg/String` | 送信 | 警告レベル |

## 警告レベルの判定基準

| バッテリー残量 | 出力 | 状態 |
|---|---|---|
| 51～100% | `NORMAL` | 正常 |
| 21～50% | `CAUTION` | 注意 |
| 6～20% | `WARNING` | 充電推奨 |
| 0～5% | `CRITICAL` | 至急充電 |
| 0%未満または100%超 | `ERROR` | 入力値異常 |

## 重複通知の防止

例えば、バッテリー残量が20%、19%、18%、5%の順に変化した場合、
20%で `WARNING` を通知し、19%と18%では通知しません。
5%になると警告レベルが変化するため、`CRITICAL` を通知します。

## 使用方法

ワークスペースの `src` ディレクトリに本パッケージを配置してください。
以下では、ワークスペースを `~/ros2_ws` とします。

### ビルド

```bash
$ cd ~/ros2_ws
$ source /opt/ros/jazzy/setup.bash
$ colcon build --packages-select battery_alert
$ source install/setup.bash
```

### ノードの起動

1つ目のターミナルで以下を実行します。

```bash
$ ros2 run battery_alert battery_monitor
```

### 警告の受信

2つ目のターミナルで以下を実行します。

```bash
$ source /opt/ros/jazzy/setup.bash
$ ros2 topic echo /battery_alert
```

### バッテリー残量の送信

3つ目のターミナルで以下を実行します。
バッテリー残量が15%の場合の例です。

```bash
$ source /opt/ros/jazzy/setup.bash
$ ros2 topic pub --once /battery_level std_msgs/msg/Int32 "{data: 15}"
```


### 実行結果

起動後、最初に15%を送信すると、2つ目のターミナルに以下の結果が表示されます。

```text
data: WARNING
---
```

続いて、80%を送信します。

```bash
$ ros2 topic pub --once /battery_level std_msgs/msg/Int32 "{data: 80}"
```

```text
data: NORMAL
---
```

終了するときは、各ターミナルで `Ctrl + C` を押してください。

## テスト方法

テストには `pytest` を使用します。
以下のコマンドで自動テストを実行できます。

```bash
$ cd ~/ros2_ws/src/battery_alert
$ source /opt/ros/jazzy/setup.bash
$ python3 -m pytest test/test_battery.py test/test_communication.py -v
```

### テスト内容

- バッテリー残量の境界値の判定
- 範囲外の入力に対する異常判定
- ROS 2のトピックを使用した送受信
- 同じ警告レベルの重複通知の防止

GitHub Actionsを使用して、push時とプルリクエスト時に
ビルドと自動テストを実行します。

## ライセンス

本ソフトウェアはMITライセンスの下で公開しています。
詳細は [LICENSE](LICENSE) を参照してください。


## 著作権

Copyright (c) 2026 Shoma Sato


