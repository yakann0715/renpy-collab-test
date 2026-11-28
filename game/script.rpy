# 変更メモ (2026-11-28, 演出担当 / director-work):
# - 雛形のサンプル台詞を、本作「デスゲーム推理ADV」第1章の入口に差し替えた。
# - 登場人物・背景の定義はこのファイルに集約し、本文は story_chapter1.rpy、
#   捜査と推理は deduction.rpy に分割した (RULES「1ファイルに詰めない」)。
# - 背景と立ち絵は当面ダミー (Solid) で代用する。本番素材が来たら
#   assets_manifest.txt の名前で差し替えるだけでよい形にしてある。

# 登場人物
define s  = Character("シゲト", color="#a8d8ff")
define j  = Character("ジェナ", color="#ffd1e8")
define me = Character("メルン", color="#e6c8ff")
define re = Character("レイ", color="#9be8ff")
define ra = Character("レンジ", color="#ff9a7a")
define se = Character("セン", color="#ffe27a")
define ai = Character("アイ", color="#c8ffb0")
define ke = Character("ケイ", color="#c0c0c0")
define pi = Character("ピーター", color="#ffb36b")
define do = Character("ドーラ", color="#b0ffd9")
define ei = Character("電影ライダー", color="#ff6b6b")
define bc = Character("？？？", color="#888888")
define kanri = Character("管理人", color="#ffffff")

# 背景 (ダミー: 色ベタ。本番背景が来たら同名で差し替える)
image bg black = Solid("#000000")
image bg blood_classroom = Solid("#3a0d12")
image bg beach = Solid("#7fb2c9")
image bg ship = Solid("#5d4a2f")
image bg restaurant = Solid("#6e5233")
image bg forest = Solid("#2e4a2a")
image bg school = Solid("#4c4637")
image bg corridor = Solid("#3d3a33")
image bg classroom = Solid("#574f3d")
image bg ship_room = Solid("#46586e")
image bg freezer = Solid("#35566e")
image bg trial = Solid("#2a1030")

# 立ち絵 (ダミー: 色ベタの人型シルエット)
image jena dummy = Transform(Solid("#e8a0c0"), xysize=(240, 420))
image shigeto dummy = Transform(Solid("#7ab0e0"), xysize=(240, 420))
image merun dummy = Transform(Solid("#b388ff"), xysize=(240, 420))
image jena cutin = Transform(Solid("#e8a0c0"), xysize=(560, 760))
image merun stare = Transform(Solid("#6a1b9a"), xysize=(760, 900))
image rei dummy = Transform(Solid("#4fc3f7"), xysize=(240, 420))
image range dummy = Transform(Solid("#ff7043"), xysize=(240, 420))
image sen dummy = Transform(Solid("#ffd54f"), xysize=(240, 420))
image ai dummy = Transform(Solid("#aed581"), xysize=(240, 420))
image kei dummy = Transform(Solid("#90a4ae"), xysize=(240, 420))
image peter dummy = Transform(Solid("#ffb74d"), xysize=(240, 420))
image dora dummy = Transform(Solid("#80cbc4"), xysize=(240, 420))
image eiden dummy = Transform(Solid("#e57373"), xysize=(240, 420))

transform small_shake:
    xoffset 0
    linear 0.05 xoffset 10
    linear 0.05 xoffset -10
    linear 0.05 xoffset 6
    linear 0.05 xoffset -6
    linear 0.05 xoffset 0
    repeat

label start:
    jump chapter1_prologue
