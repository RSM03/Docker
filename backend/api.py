from flask import Flask, request, jsonify
from flask_cors import CORS
import re

app = Flask(__name__)
CORS(app)  # Permitir CORS para requests desde el frontend

def safe_eval(expression):
    """
    Función para evaluar expresiones matemáticas de forma segura
    """
    # Eliminar espacios en blanco
    expression = expression.replace(' ', '')
    
    # Solo permitir números, operadores básicos y paréntesis
    allowed_chars = re.compile(r'^[0-9+\-*/().]+$')
    if not allowed_chars.match(expression):
        raise ValueError("Expresión contiene caracteres no válidos")
    
    # Evitar expresiones vacías
    if not expression:
        raise ValueError("Expresión vacía")
    
    try:
        # Evaluar la expresión de forma segura
        result = eval(expression, {"__builtins__": {}}, {})
        return result
    except ZeroDivisionError:
        raise ValueError("División por cero")
    except Exception as e:
        raise ValueError(f"Error en la expresión: {str(e)}")

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        
        if not data or 'expression' not in data:
            return jsonify({
                'error': 'Se requiere el campo "expression" en el JSON'
            }), 400
        
        expression = data['expression']
        result = safe_eval(expression)
        
        return jsonify({
            'expression': expression,
            'result': result
        })
        
    except ValueError as e:
        return jsonify({
            'error': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'error': 'Error interno del servidor'
        }), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)