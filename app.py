from flask import Flask,request,render_template,redirect,url_for
import datetime
app=Flask(__name__)
users={}
statements={}
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
       uname=request.form['username']
       password=request.form['password']
       pin_no=request.form['pin']
       if uname not in users:
          users[uname]={'password':password,'pin_number':pin_no,'amount':0}
          return redirect(url_for('login'))
       else:
            return 'account already existed'   
    return render_template('register.html')
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        login_user_name=request.form['username']
        login_password=request.form['password']
        login_pin_no=request.form['pin']
        if login_user_name in users:
            stored_passwords=users[login_user_name]['password']
            if stored_passwords==login_password:
                stored_pinno=users[login_user_name]['pin_number']
                if  stored_pinno==login_pin_no:
                    return redirect(url_for('dashboard',username=login_user_name))
                else:
                    return 'pin number wrong'
            else:
                return 'password wrong'
        else:
            return 'user not found'
    return render_template('login.html')
@app.route('/dashboard/<username>')  
def dashboard(username):
    return render_template('dashboard.html',username=username)
@app.route('/deposit/<username>',methods=['GET','POST'])
def deposit(username):
    if request.method=='POST':
        deposit_amount=int(request.form['amount'])
        if deposit_amount<0:
            return 'Invalid amount'
        elif deposit_amount> 50000:
            return 'amount exceeded 50000 pls give less than 50k'
        elif deposit_amount> 0 and deposit_amount<=50000:
            balance_amount=users[username]['amount']
            users[username]['amount']=balance_amount+deposit_amount
            deposite_date=datetime.datetime.now()
            data=(deposit_amount,deposite_date)
            if username in statements:
                statements[username]['deposit'].append(data)
            else:
                 statements[username]={'deposit':[data]}   
            return f'{statements}'  
    return render_template('deposit.html',username=username)
@app.route('/withdraw/<username>',methods=['GET','POST'])
def withdraw(username):
    if request.method=='POST':
        withdraw_amount=int(request.form['amount'])#10
        balance_amount=users[username]['amount']
        if withdraw_amount>balance_amount:
            return f'Amount {withdraw_amount}exceeded than the balance{balance_amount}'
        elif withdraw_amount<=0:
            return f'invalid amount{withdraw_amount}'
        elif withdraw_amount >0 and withdraw_amount<=balance_amount:       
             users[username]['amount']=users[username]['amount']-withdraw_amount
             withdraw_date=datetime.datetime.now()
             data=(withdraw_amount,withdraw_date)
             if 'withdraw' in statements[username]:
                statements[username]['withdraw'].append(data)
             else:
                 statements[username]['withdraw']=[data]
                 return redirect(url_for('balance',username=username))
        else:
            return 'invalid data'         
             
    return render_template('withdraw.html')
@app.route('/balance/<username>')
def balance(username):
    balance_amount=users[username]['amount']
    return render_template('balance.html',balance_amount=balance_amount,username=username)
@app.route('/statmentsdata/<username>')
def statementsdata(username):
    if username in statements:
       user_statements=statements[username]
       return render_template('statments.html',user_statements=user_statements)
    else:
         return 'No statements Found'
@app.route('/logout')
def logout():
    return redirect(url_for('login'))
@app.route('/accountdelete/<username>')
def accountdelete(username):
    users.pop(username)
    return redirect(url_for('home'))         

app.run(debug=True,use_reloader=True)    