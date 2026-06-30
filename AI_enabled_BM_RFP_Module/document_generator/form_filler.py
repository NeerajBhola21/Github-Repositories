#this file will contain the code to fill a form with data.  



from docx import Document

def fill_form(template,data): # the template is the template for the form. the data is the data to be filled in the form.

    doc = Document(template) # open the template document.

    for p in doc.paragraphs: # iterate through the paragraphs in the document.

        for key,value in data.items(): # iterate through the data.

            if key in p.text: # if the key is in the text of the paragraph.

                p.text = p.text.replace(key,value) # replace the key with the value.

    doc.save("output.docx") # save the document as a word document.