In forms.py enter teh fields you ant user to enter along with a hidden field
The hidden field is to identify bot entry's
The hidden field must be mentioned with required as False, so that the minimum default validation is avoided
In clean method, obtain the value of hidden field and check teh length of the characters in that field
If length>0 i.e., some data is entered into hidden field which is identified as bot entered the value, so raise and exception
