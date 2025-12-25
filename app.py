from flask import Flask,redirect,url_for,request, render_template
from flask_sqlalchemy import SQLAlchemy
import os

project_dir = os.path.dirname(os.path.abspath(__file__))
database_file = "sqlite:///{}".format(os.path.join(project_dir,"mydatabase.db"))


app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = database_file
db = SQLAlchemy(app)


class Book(db.Model):
    name = db.Column(db.String(100),unique=True,nullable = False,primary_key=True)
    author = db.Column(db.String(100),nullable = False)




@app.route('/addbook')
def addbook():
    return render_template('addbook.html')


@app.route('/submitbook',methods = ['POST'])
def submitbook():
    name = request.form['name']
    author = request.form['author']

    # name = request.form.get('name')
    # author = request.form.get('author')

    book = Book(name=name,author=author)
    db.session.add(book)
    db.session.commit()

#    return ' Data submitted successfully ,Book name is %s and author is %s' %(name,author)
    return redirect('/books')

@app.route('/updatebooks')
def updatebooks():
    books = Book.query.all()
    return render_template('updatebooks.html',books=books)

@app.route('/update',methods=['POST'])
def update():
    newname = request.form['newname']
    oldname = request.form['oldname']
    newauthor = request.form['newauthor']

    book = Book.query.filter_by(name=oldname).first()
    book.name = newname
    book.author = newauthor
    db.session.commit()
    return redirect('/books')

@app.route('/delete',methods=['POST'])
def delete():
    name = request.form['name']
    book = Book.query.filter_by(name=name).first()
    db.session.delete(book)
    db.session.commit()
    return redirect('/books')




# @app.route('/')
# def home():
#     return '<h1>This is an index page</h1>'

# @app.route('/profile/<username>')
# def profile(username):
#     return '<h1>This is a profile page for %s</h1>' % username

# @app.route('/portfolio/<int:id>')
# def portfolio(id):
#     return '<h1>This is a portfolios page for %d</h1>' % id

'''@app.route('/admin')
def welcome_admin():
    return 'Welcome admin'


@app.route('/guest/<guest>')
def welcome_guest(guest):
    return 'Welcome guest %s' % guest 

@app.route('/user/<name>')
def welcome_user(name):
    if name =='admin':
        return redirect(url_for ('welcome_admin'))
    else:
        return redirect (url_for ('welcome_guest',guest=name))'''


# receiving request 
"""@app.route('/')
def index():
    return 'This is the request made by the client %s ' % request.headers"""

# render templates 
@app.route('/')
def index():
    return render_template('index.html') 



# passing dyanmic data
@app.route('/profile/<username>')
def profile(username):
    isActive = True
    return render_template('profile.html',username=username,isActive = False)





@app.route('/books')
def books():
#    books = [{'name':'Book 1','author':'Author 1','cover':'https://www.mswordcoverpages.com/wp-content/uploads/2018/10/Book-cover-page-3-CRC.png'},
#             {'name':'Book 2','author':'Author 2','cover':'https://www.mswordcoverpages.com/wp-content/uploads/2018/10/Book-cover-page-3-CRC.png'},
#             {'name':'Book 3','author':'Author 3','cover':'https://www.mswordcoverpages.com/wp-content/uploads/2018/10/Book-cover-page-3-CRC.png'},
#             {'name':'Book 4','author':'Author 4','cover':'https://www.mswordcoverpages.com/wp-content/uploads/2018/10/Book-cover-page-3-CRC.png'},
#             {'name':'Book 5','author':'Author 5','cover':'https://www.mswordcoverpages.com/wp-content/uploads/2018/10/Book-cover-page-3-CRC.png'},]
    books = Book.query.all()
    return render_template('book.html',books = books)

if __name__ == '__main__':
    app.run(debug = True)