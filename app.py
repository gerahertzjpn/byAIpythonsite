from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


# クイズの問題リスト（explanation フィールドを追加）
QUESTIONS = [
    {
        "id": "q1",
        "text": "Pythonで変数 x に数値「10」を代入するには？",
        "options": [
            "x == 10",
            "x = 10",
            "x := 10",
            "int x = 10"
        ],
        "answer": "x = 10",
        "explanation": "Pythonでは = を使って変数に値を代入します。== は値を比較する演算子なので、代入には使えません。"
    },
    {
        "id": "q2",
        "text": "次のコードを実行すると何が出力される？\n\nx = 5\nif x > 3:\n    print('大きい')",
        "options": [
            "大きい",
            "小さい",
            "エラーになる",
            "何も出力されない"
        ],
        "answer": "大きい",
        "explanation": "x = 5 は 3 より大きいので、if の条件（x > 3）が True になります。そのためインデントされたブロックが実行され「大きい」が表示されます。"
    },
    {
        "id": "q3",
        "text": "forループで 0, 1, 2, 3, 4 と繰り返すには？",
        "options": [
            "for i in range(4):",
            "for i in range(5):",
            "for i = 0 to 4:",
            "foreach i in 5:"
        ],
        "answer": "for i in range(5):",
        "explanation": "range(5) は 0 から 4 まで（合計5つ）の数を生成します。range(4) だと 0〜3 の4つになるので注意しましょう。"
    },
    {
        "id": "q4",
        "text": "次のリストの2番目の要素を取り出すには？\n\nfruits = ['apple', 'banana', 'cherry']",
        "options": [
            "fruits[0]",
            "fruits[1]",
            "fruits[2]",
            "fruits.get(2)"
        ],
        "answer": "fruits[1]",
        "explanation": "Pythonのリストはインデックスが 0 から始まります。1番目が[0]、2番目が[1]、3番目が[2]です。banana は インデックス 1 にあります。"
    },
    {
        "id": "q5",
        "text": "Pythonで関数を定義するときに使うキーワードは？",
        "options": [
            "function",
            "func",
            "def",
            "define"
        ],
        "answer": "def",
        "explanation": "Pythonでは def キーワードを使って関数を定義します。JavaScriptの function、Goの func とは異なります。"
    }
]


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/quiz')
def quiz():
    return render_template('quiz.html', questions=QUESTIONS)


@app.route('/result', methods=['POST'])
def result():
    score = 0
    review = []

    for q in QUESTIONS:
        user_answer = request.form.get(q['id'], '')
        is_correct = (user_answer == q['answer'])
        if is_correct:
            score += 1
        review.append({
            "text": q['text'],
            "user_answer": user_answer if user_answer else "（未回答）",
            "correct_answer": q['answer'],
            "explanation": q['explanation'],
            "is_correct": is_correct
        })

    total = len(QUESTIONS)
    percent = int(score / total * 100)

    if score <= 2:
        level = '初級'
    elif score <= 4:
        level = '中級'
    else:
        level = '上級'

    return render_template(
        'result.html',
        score=score,
        total=total,
        level=level,
        percent=percent,
        review=review
    )


@app.route('/lesson/<level>')
def lesson(level):
    if level not in ['初級', '中級', '上級']:
        return redirect(url_for('index'))
    return render_template('lesson.html', level=level)


if __name__ == '__main__':
    app.run(debug=True)
