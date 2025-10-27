from peewee import *
from flask import Flask, render_template, request, url_for, redirect

app = Flask(__name__)

global appType 
appType = 'Monolith'

database = SqliteDatabase('carsweb.db')

class BaseModel(Model):
    class Meta:
        database = database

class TBCars(BaseModel):
    carname = TextField()
    carbrand = TextField()
    carmodel = TextField()
    carprice = TextField()

def create_tables():
    with database:
        database.create_tables([TBCars])

# ──────────────────────────────────────────────
# HOME
@app.route('/')
def indeks():
    return render_template('index.html', appType=appType)

# ──────────────────────────────────────────────
# CREATE
@app.route('/createcar')
def createcar():
    return render_template('createcar.html', appType=appType)

@app.route('/createcarsave', methods=['POST'])
def createcarsave():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']

    # simpan di DB
    TBCars.create(
        carname=fName,
        carbrand=fBrand,
        carmodel=fModel,
        carprice=fPrice
    )
    return redirect(url_for('readcar'))

# ──────────────────────────────────────────────
# READ
@app.route('/readcar')
def readcar():
    rows = TBCars.select()
    return render_template('readcar.html', rows=rows, appType=appType)

# ──────────────────────────────────────────────
# UPDATE
@app.route('/updatecar')
def updatecar():
    rows = TBCars.select()
    return render_template('updatecar.html', rows=rows, appType=appType)

@app.route('/updatecarsave', methods=['POST'])
def updatecarsave():
    old_name = request.form['oldName']
    new_name = request.form['carName']
    new_brand = request.form['carBrand']
    new_model = request.form['carModel']
    new_price = request.form['carPrice']

    query = TBCars.update(
        carname=new_name,
        carbrand=new_brand,
        carmodel=new_model,
        carprice=new_price
    ).where(TBCars.carname == old_name)
    
    query.execute()
    return redirect(url_for('readcar'))

# ──────────────────────────────────────────────
# DELETE
@app.route('/deletecar')
def deletecar():
    rows = TBCars.select()
    return render_template('deletecar.html', rows=rows, appType=appType)

@app.route('/deletecarsave', methods=['POST'])
def deletecarsave():
    fName = request.form['carName']
    car_delete = TBCars.delete().where(TBCars.carname == fName)
    car_delete.execute()
    return redirect(url_for('readcar'))

# ──────────────────────────────────────────────
# SEARCH
@app.route('/searchcar')
def searchcar():
    keyword = request.args.get('keyword', '')
    results = []
    if keyword:
        results = TBCars.select().where(
            (TBCars.carname.contains(keyword)) |
            (TBCars.carbrand.contains(keyword)) |
            (TBCars.carmodel.contains(keyword))
        )
    return render_template('searchcar.html', results=results, keyword=keyword, appType=appType)

# ──────────────────────────────────────────────
# HELP
@app.route('/help')
def help():
    return "Ini halaman Help"


if __name__ == '__main__':
    create_tables()
    app.run(
        port=5010,
        host='0.0.0.0',
        debug=True
    )
