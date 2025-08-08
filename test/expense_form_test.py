from llm.categorizer import categorize_expense

@app.route('/add', methods=['POST'])
def add_expense():
    if 'user' not in session:
        return redirect('/login')

    amount = request.form['amount']
    note = request.form['note']
    user_id = session['user']['id']

    
    result = categorize_expense(note)
    category = result.category

    
    supabase.table('expenses').insert({
        'user_id': user_id,
        'amount': float(amount),
        'note': note,
        'category': category,
        'confidence': result.confidence,
    }).execute()

    return redirect('/dashboard')
