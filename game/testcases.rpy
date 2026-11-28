# 変更メモ (2026-11-28, 演出担当): 雛形サンプルのテストを第1章冒頭に合わせて差し替え。
# プロローグはメニューが出ない地の文だけなので、進めるだけの内容にしてある。
# 捜査・推理パートのメニュー分岐は自動テストでは踏まず、実機確認で担保する。
testsuite global:
    testcase playthrough:
        run Start()
        pause 1.5
        advance
        pause 1.5
        advance
        pause 1.5
        advance
        pause 1.5
        advance
        pause 1.5
