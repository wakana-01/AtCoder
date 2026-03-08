#診断用の変数を０で初期化
type_a=0
type_b=0
print("---簡単診断スタート---")
#質問１
print("質問１:休日の過ごし方は？(1:外出,2:家でゆっくり)")
answer1=input("数字を選んでね")
if answer1=="1":
    type_a+=1
else:
    type_b+=1
#質問２
print("質問2:友達と遊ぶときは？(１:大人数,2:少人数)")
answer2=input("数字を選んでね:")
if answer2=="1":
    type_a+=1
#判定結果を表示
print("\n---結果発表---")
if type_a>=type_b:
    print("あなたは「アクティブ派」です！")
else:
    print("あなたは「インドア派」です！")
