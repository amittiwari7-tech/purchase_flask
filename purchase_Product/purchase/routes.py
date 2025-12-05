from flask import Blueprint ,url_for, render_template,redirect,request,flash,current_app,session
import os
from ..database import create_connection

purchase_bp = Blueprint('purchase',__name__,template_folder="templates",static_folder="static",static_url_path="/purchase/static")


@purchase_bp.route("/purchase",methods=['POST','GET'])

def showPurchasePage():
    
     #load Data in Html Table
    connection = create_connection()
    cur= connection.cursor() 
    query = "Select * from combine_purchase "
    cur.execute(query)
    user = cur.fetchall()
    
    
    if request.method =='POST':
        billNumber = request.form.get('billnum')
        date = request.form.get('date')
        billFrom = request.form.get('billfrom')
        bilTo = request.form.get('billto')
        file = request.files['file']
        itemName = request.form.getlist("item_name[]")
        qty = request.form.getlist("qty[]")
        rate = request.form.getlist("rate[]")
        gstrate = request.form.getlist("gst_rate[]")
        gstamt = request.form.getlist("gst_amt[]")
        total = request.form.getlist("total[]")
      
        try:
        
            fileName = file.filename
            if file and fileName:
                upload_Folder = "purchase//static/uploads"
                folder_path = os.path.join(current_app.root_path,upload_Folder)
                savefile = os.path.join(folder_path,fileName)
                file.save(savefile)
                
            connection = create_connection()
            
            cur = connection.cursor()
            
            
            #insert single Data in Table
            
            query = "INSERT INTO purchase_main(bill_num,invoice_date,bill_from,bill_to,upload_file) values(%s,%s,%s,%s,%s)"
            cur.execute(query,(billNumber,date,billFrom,bilTo,fileName))
            
            
            
            #insert table rows
            item_query = "INSERT INTO purchase_item(item_name,qty,rate,gst,gst_amt,total,bill_number) values(%s,%s,%s,%s,%s,%s,%s)"
            for i in range(len(itemName)):
               cur.execute(item_query,(itemName[i] or None ,qty[i] or  0 ,rate[i] or 0 ,gstrate[i] or  0, gstamt[i] or 0,total[i] or 0,billNumber or 0 ))    
            
            return redirect(url_for('purchase.loadPage'))
           
            
        except Exception as e:
            print(e)    
            
        finally:
            connection.commit()
            cur.close()    
            connection.close()
            
    if session.get('userinfo'):         
        
       return render_template("purchase.html",data =user)
    else:
        return render_template("login.html")    


@purchase_bp.route("/logout",methods=['POST','GET'])
def logout():
    if session.get('userinfo'):
        session.pop("userinfo")
        return render_template('login.html')
    
    
    
   
    