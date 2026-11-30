from flask import Blueprint, render_template, session, redirect, url_for
from app.database.firebase_config import get_db

historico_bp = Blueprint('historico', __name__)

@historico_bp.route('/historico')
def historico():
    if 'user_id' not in session:
        return redirect(url_for('login.login'))
        
    try:
        db = get_db()
        user_id = session.get('user_id')
        
        # Buscar do Firestore
        docs = db.collection('historico')\
                 .where('user_id', '==', user_id)\
                 .order_by('date_created', direction='DESCENDING')\
                 .stream()
        
        transcricoes = []
        for doc in docs:
            data = doc.to_dict()
            # Formatar data para exibição
            if 'date_created' in data:
                data['date_created_str'] = data['date_created'].strftime('%d/%m/%Y %H:%M')
            transcricoes.append(data)
            
        return render_template('historico.html', transcricoes=transcricoes)
    except Exception as e:
        print(f"Erro ao buscar histórico: {e}")
        return render_template('historico.html', transcricoes=[])
