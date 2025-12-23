from app import app
from controllers.resumes_cont import Resumes

resume = Resumes()

@app.route('/resumes')
def resumes():
    """this funcation is to get all resumes"""
    return resume.get_all_resume()

@app.route('/resumes/<int:resumes_id>',methods=['get'])
def resume_by_id(resumes_id):
    """this funcation is to get resume by id"""
    return resume.get_resume_by_id(int(resumes_id))

@app.route('/resumes',methods=["post"])
def create():
    """this funcation is ised to create a resume"""
    return resume.add_resume()

@app.route('/resumes/<int:resumes_id>',methods=['PUT'])
def update_resume(resumes_id):
    """this funcation is used to update a resume"""
    return resume.update_resume(resumes_id)

@app.route('/resumes/<int:resumes_id>',methods=['delete'])
def delete_resume(resumes_id):
    """this funcation is to delete a resume"""
    return resume.delete_resume(int(resumes_id))


