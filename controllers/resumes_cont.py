import pymysql
from flask import request,make_response

Connection = pymysql.connect(host="localhost",user="root",port=3306,password='',database="school",cursorclass=pymysql.cursors.DictCursor)
query=Connection.cursor()

class Resumes:
    """this class is to define all routes for resumes"""

    def get_all_resume(self):
        """this funcation is to get all resumes"""
        try:
            query=Connection.cursor()
            query.execute("select * from resume")
            all=query.fetchall()
            
            
            return make_response({"massage":"select all resumes","data":all},200)
        except Exception as e:
            return make_response({"error":str(e)},400)


            
    def add_resume(self):
        """this funcation is to create a resumes"""
        try:
            data = request.get_json()
            create= """insert into resume (name,email,phone_number,address,	education,experience,skills) values
            (%s,%s,%s,%s,%s,%s,%s)"""
            values=(
                   data['name'],
                data['email'],
                data['phone_number'],
                data['address'],
                data['education'],
                data['experience'],
                data['skills']
            )
            query.execute(create,values)
            Connection.commit()
            return make_response({'success':'resume data create successfully!!!'})
        except Exception as e:
            return make_response({"error":str(e)},400)
        

    def get_resume_by_id(self,resumes_id):
        """this funcation is to update a resume"""

        try:
            query=Connection.cursor()
            query.execute(f"select * from resume where id={resumes_id}")
            data=query.fetchone()
            if not data:
                return make_response({"meassage":"resume not found"},400)
            return make_response({"massage":"resume fectched successfully","data":data},200)
        except Exception as e:
            return make_response({"error":str(e)},400)

        # return 'this funcation is to get resume a resume'
    def update_resume(self,resumes_id):
        try:
            data=request.get_json()
            cursor = Connection.cursor()
            
       
            query="""update resume set name=%s,email=%s,phone_number=%s,address=%s,education=%s,experience=%s,skills=%s where id=%s"""
            values=(
                    data['name'],
                data['email'],
                data['phone_number'],
                data['address'],
                data['education'],
                data['experience'],
                data['skills'],
                resumes_id
            )
            print("sql:",query)
            print("values:",values)
            print("placeholders:",query.count("%s"))
            cursor.execute(query,values)
            Connection.commit()
            return make_response({"massage":"inseted data successfully"},200)
        except Exception as e:
            return make_response({"error":str(e)} ,400)
        # return 'thsi funcation is to update a resune'
    def delete_resume(self,resumes_id):
        try:
            query.execute(f"delete from resume where id={resumes_id}")
            Connection.commit()
            return make_response({"message":"resumes data delete successfully!!!"},400)
        except Exception as e:
            return make_response({"error":str(e)},200)
        # return 'this funcation is to delete a resume'
    