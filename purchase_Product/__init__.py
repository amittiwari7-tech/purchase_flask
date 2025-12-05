from flask import Flask
from purchase_Product.auth.routes import auth_bp
from purchase_Product.purchase.routes import purchase_bp

def create_app():
    
    app = Flask(__name__)
    
    app.secret_key="adjahdjkhfji25465475dfjfguhguh"
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(purchase_bp)
    
    return app
    