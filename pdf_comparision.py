from flask import Flask, flash, request, redirect, render_template, send_file
from skimage.metrics import structural_similarity as compare_ssim
import imutils
import cv2
from PIL import Image
import os
import numpy
import random
import string
from pdf2jpg import pdf2jpg
from shutil import copyfile
from fpdf import FPDF
import base64
import io
basic_path= "c:/Users/eshwa/Downloads/PythonApp/PythonApp/static/"
UPLOAD_FOLDER = basic_path+"pdfs"
image_extraction = basic_path+"img/extracted/"
modified = basic_path+"modified/"
modified_dir = basic_path+"modified"
result_folder = basic_path+"result"
pdfs = basic_path+"result_pdfs"

app = Flask(__name__, template_folder='templates')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.secret_key = "secret key"
display_array=[]
dis1_array=[]
gheight = []
@app.route('/')
def upload_form():
    return render_template('pdf_comparision.html')

@app.route('/loading',methods=["GET","POST"])

def loading():
    print("loading images")
    file1 = request.files["dropzone1file"]
    file2 = request.files["dropzone2file"]
    pg = request.form["page_value1"]
    num_of_pages = request.form["num_of_pages"]
    print("file is.............",file1)
    print(num_of_pages)
    file1.save(os.path.join(app.config['UPLOAD_FOLDER'],"inputfile1.pdf"))
    file2.save(os.path.join(app.config['UPLOAD_FOLDER'],"inputfile2.pdf"))
    
    pdf_file1 = UPLOAD_FOLDER+"/inputfile1.pdf"
    pdf_file2 = UPLOAD_FOLDER+"/inputfile2.pdf"

    pg = int(pg)
    pg_no= pg -1
    pg_no = str(pg_no)
    
    result1 = pdf2jpg.convert_pdf2jpg(pdf_file1,image_extraction, pages="ALL")
    result2 = pdf2jpg.convert_pdf2jpg(pdf_file2,image_extraction, pages="ALL")


    test = os.listdir(modified)
    for images in test:
        os.remove(os.path.join(modified, images)) 
    all_pdfs = os.listdir(pdfs)
    for pdf in all_pdfs:
        os.remove(os.path.join(pdfs, pdf)) 

    test = os.listdir(basic_path+"img/extracted/inputfile1.pdf_dir")
    su=0
    for ig in test:
        name = ig
        ig1 = ig.split("_")
        ig = ig1[0]
        copyfile(basic_path+"img/extracted/inputfile1.pdf_dir/"+name,modified+ig+".jpg")
        su=su+1

    output_path = imagedifference(pg_no,int(num_of_pages))

    return output_path


@app.route('/page',methods=["GET","POST"])
def page():
    print("getting page differences")
    pg = request.form["page_value1"]
    print("in /page ",pg)
    pg = int(pg)
    pg_no= pg -1
    pg_no = str(pg_no)
    num_of_pages = request.form["num_of_pages"]
    
    print("page is",dis1_array[int(pg_no)])
    return dis1_array[int(pg_no)]



def imagedifference(res,num_of_pages):

    test = os.listdir(result_folder)
    dis1_array.clear()
    
    for ig in test:

        for images in os.listdir(result_folder+"/"+ig) :
      
            if images.endswith(".png"):
                os.remove(os.path.join(result_folder+"/"+ig+"/", images))

        os.rmdir(os.path.join(result_folder, ig))

   



    # Generate a random string of length 7 for the output file name.
    def randStr(chars = string.ascii_uppercase + string.ascii_lowercase, N=10):
        return ''.join(random.choice(chars) for _ in range(N))

    
    folder_name = randStr(N=5)
    os.mkdir(os.path.join(result_folder,folder_name))
    
    
    for i in range(0,num_of_pages):
        ans = randStr(N=7)
        max1=0
        diff1=""
        imageb1=""
        second_page = 0
        imageA = cv2.imread(image_extraction+"inputfile1.pdf_dir/"+str(i)+"_inputfile1.pdf.jpg")
        
        img=Image.open(image_extraction+"inputfile1.pdf_dir/"+str(i)+"_inputfile1.pdf.jpg")
        basewidth=512
        wpercent = (basewidth/float(img.size[0]))
        
        hsize = int((float(img.size[1])*float(wpercent)))
        gheight.append(hsize)
        
        imageA = cv2.resize(imageA, (basewidth, hsize),interpolation=cv2.INTER_AREA)
        imageA = cv2.cvtColor(imageA,cv2.COLOR_BGR2RGB)
        grayA = cv2.cvtColor(imageA, cv2.COLOR_RGB2GRAY)
       
        for j in range(0,num_of_pages):
           
            
            imageB = cv2.imread(image_extraction+"inputfile2.pdf_dir/"+str(j)+"_inputfile2.pdf.jpg")
    

            # Resizing the images, both the images should be of same size NXN
            
            imageB = cv2.resize(imageB,(basewidth, hsize),interpolation=cv2.INTER_AREA)

            # convert the images to grayscale
            imageB = cv2.cvtColor(imageB,cv2.COLOR_BGR2RGB)
            grayB = cv2.cvtColor(imageB, cv2.COLOR_RGB2GRAY)

            # Compare the images using Structural Similarity Index
            (score, diff) = compare_ssim(grayA, grayB, full=True)
            diff = (diff * 255).astype("uint8")

            # The score is between the range of 0 to 1, if it is 1 there is a perfect match
            print("SSIM: {}".format(score))
        
            if(score>max1):
                print(score)
                max1=score
                diff1=diff
                imageb1=imageB
                second_page=j
                print(max1)

        # threshold the difference image, followed by finding contours to
        # obtain the regions of the two input images that differ
        thresh = cv2.threshold(diff1, 0, 255,
        cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)[1]
        cnts = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE)
        cnts = imutils.grab_contours(cnts)
    
            # loop over the contours (contours = differences between the two images)

        diffcount=0
        coord=""
        for c in cnts:
            # compute the bounding box of the contour and then draw the
            # bounding box on both input images to represent where the two
            # images differ
            (x, y, w, h) = cv2.boundingRect(c)
            
            
            if(coord!=""):
               coord=coord+"+"+str(x)+"+"+str(y)+"+"+str(w)+"+"+str(h)+"+"+"false"
            else:
               coord=coord+str(x)+"+"+str(y)+"+"+str(w)+"+"+str(h)+"+"+"false"
            font = cv2.FONT_HERSHEY_SIMPLEX  
            org = (x+2,y-2) 
            fontScale =0.5
            color = (255, 0, 0) 
            thickness = 1
            diffcount=diffcount+1
            a=str(diffcount)
            
        img_A= Image.fromarray(imageA, 'RGB')
        img_B= Image.fromarray(imageb1, 'RGB')
        img1="A"

        img_A.save(result_folder+"/"+folder_name+"/imgA.png")
        img_B.save(result_folder+"/"+folder_name+"/imgB.png")        
        image1=cv2.imread(result_folder+"/"+folder_name+"/imgA.png")
        image2=cv2.imread(result_folder+"/"+folder_name+"/imgB.png")
        diff=cv2.subtract(image1,image2)
        difference = Image.fromarray(diff)
        difference.save(result_folder+"/"+folder_name+"/difference.png")
        


        im1 = Image.open(result_folder+"/"+folder_name+"/imgB.png")
        im2 = Image.open(result_folder+"/"+folder_name+"/difference.png")
        mask = Image.new("L", im1.size, 128)
        im = Image.composite(im1, im2, mask)
        
        im1.save(result_folder+"/"+folder_name+"/"+ans+".png")
        img_A=cv2.resize(image1,(2481,3510))
        cv2.imwrite(result_folder+"/"+folder_name+"/imgA.png",img_A)
        grid = Image.open(result_folder+"/"+folder_name+"/imgA.png")
        width, height = grid.size
       
        if(max1>=1):
            str1="Identical"
        else:
            str1="Different"

        os.rename(result_folder+"/"+folder_name+"/"+ans+".png",result_folder+"/"+folder_name+"/"+str(i)+"_result.png")
        # output image path
        re="/static/result/"+folder_name+"/"+str(i)+"_result.png"
        
        final_string= re+"*"+str1+"*"+str(second_page+1)+"*"+coord
        
        dis1_array.append(final_string)
        
    return dis1_array[0]

@app.route('/page2',methods=["GET","POST"])
def page2():
    pg = request.form["page_value1"]
    
    pg = int(pg)
    pg_no= pg -1
    pg_no = str(pg_no)
    num_of_pages = request.form["num_of_pages"]
   
    main=dis1_array[0]
    for i in range(1,len(dis1_array)):
        main=main+"#"+dis1_array[i]

    
    
    return main




@app.route('/modify',methods=["GET","POST"])

def modify():
    print("modify changes")
    pg1 = request.form["page_value1"]
    
    pg1 = int(pg1)
    pg_no1= pg1 -1
    temp = dis1_array[pg_no1]
    
    pg2= temp.split("*")
    pg_no2=int(pg2[2])-1
    
    coord=temp.split("*")
    temp1=coord[3]
    newcoord=temp1.split("+")
    rectnum=int(request.form["rectnum"])-1
    j=rectnum*5
    x=int(newcoord[j])
    y=int(newcoord[j+1])
    w=int(newcoord[j+2])
    h=int(newcoord[j+3])
    
    
    samp=Image.open(image_extraction+"inputfile2.pdf_dir/"+str(pg_no2)+"_inputfile2.pdf.jpg")
    width,height=samp.size
    grid = Image.open(image_extraction+"inputfile2.pdf_dir/"+str(pg_no2)+"_inputfile2.pdf.jpg")
    im = Image.open(modified+str(pg_no1)+".jpg")
    right=x+w
    bottom=y+h
    x=int(x*(width/512))
    y=int(y*(height/gheight[pg_no1]))
    right=int(right*(width/512))
    bottom=int(bottom*(height/gheight[pg_no1]))

    region = grid.crop((x,y,right,bottom))

    im.paste(region, (x,y,right,bottom))
    im.save(modified+str(pg_no1)+".jpg")
    samp=cv2.imread(modified+str(pg_no1)+".jpg")
    samp=cv2.resize(samp,(width,height))
    cv2.imwrite(modified+str(pg_no1)+".jpg",samp)
    
   
    
    

    path=dis1_array[pg_no1]
    
    path_array=path.split("*")
    temppath=path_array[0]+"*"+path_array[1]+"*"+path_array[2]
    cod=path_array[3]
    cod_array=cod.split("+")
    flag=cod_array[rectnum+4]
    f1="true"
    temppath1=""
    i=0
    print(cod_array)
    while(i<len(cod_array)):

        if(i==(rectnum*5)):
            print(cod_array[i])
            if(i!=0):
                temppath1=temppath1+"+"+cod_array[i]+"+"+cod_array[i+1]+"+"+cod_array[i+2]+"+"+cod_array[i+3]+"+"+f1
            else:
                temppath1=temppath1+cod_array[i]+"+"+cod_array[i+1]+"+"+cod_array[i+2]+"+"+cod_array[i+3]+"+"+f1
            i=i+5
            if(i>=len(cod_array)):
                break
        else:
            if(i!=0):
                temppath1=temppath1+"+"+cod_array[i]
            else:
                temppath1=temppath1+cod_array[i]
            i=i+1
    finalpath=temppath+"*"+temppath1
   
    dis1_array[pg_no1]=finalpath
    return dis1_array[pg_no1]


@app.route('/reject',methods=["GET","POST"])

def reject():
    print("modify changes")
    pg1 = request.form["page_value1"]
   
    pg1 = int(pg1)
    pg_no1= pg1 -1
    temp = dis1_array[pg_no1]
    
    pg2= temp.split("*")
    pg_no2=int(pg2[2])-1
    
    coord=temp.split("*")
    temp1=coord[3]
    newcoord=temp1.split("+")
    rectnum=int(request.form["rectnum"])-1
    j=rectnum*5
    
    path=dis1_array[pg_no1]
    print("path",path)
    path_array=path.split("*")
    temppath=path_array[0]+"*"+path_array[1]+"*"+path_array[2]
    cod=path_array[3]
    cod_array=cod.split("+")
    flag=cod_array[rectnum+4]
    f1="true"
    temppath1=""
    i=0
    print(cod_array)
    while(i<len(cod_array)):

        if(i==(rectnum*5)):
            print(cod_array[i])
            if(i!=0):
                temppath1=temppath1+"+"+cod_array[i]+"+"+cod_array[i+1]+"+"+cod_array[i+2]+"+"+cod_array[i+3]+"+"+f1
            else:
                temppath1=temppath1+cod_array[i]+"+"+cod_array[i+1]+"+"+cod_array[i+2]+"+"+cod_array[i+3]+"+"+f1
            i=i+5
            if(i>=len(cod_array)):
                break
        else:
            if(i!=0):
                temppath1=temppath1+"+"+cod_array[i]
            else:
                temppath1=temppath1+cod_array[i]
            i=i+1
    finalpath=temppath+"*"+temppath1
   
    dis1_array[pg_no1]=finalpath
    return dis1_array[pg_no1]



@app.route('/download1',methods=["POST"])
def download1():
    print("in download1")
    pdf=FPDF()

    cmpr = os.listdir(modified_dir)
    f = 0
    for ig in cmpr:
        print('in cmpr')
        statinfo = os.stat(modified_dir+"/"+ig)
        print('after',(statinfo.st_size/1024)/1024)
        img = Image.open(modified_dir+"/"+ig)
        img.save(modified_dir+"/"+ig, 'JPEG', quality=10)
        statinfo = os.stat(modified_dir+"/"+ig)
        print('after',(statinfo.st_size/1024)/1024)
        f +=1

    test = os.listdir(modified_dir)
    imagelist=[]
    for ig in test:
        imagelist.append(modified_dir+"/"+ig)
    imagelist1=[]
    for i in range(0,len(imagelist)):
            imagelist1.append(modified_dir+"/"+str(i)+".jpg")
    


    for imageFile in imagelist1:

        cover = Image.open(imageFile)
        width, height = cover.size
        width, height = float(width * 0.264583), float(height * 0.264583)
        # given we are working with A4 format size 
        pdf_size = {'P': {'w': 210, 'h': 297}, 'L': {'w': 297, 'h': 210}}
        # get page orientation from image size 
        orientation = 'P' if width < height else 'L'
        #  make sure image size is not greater than the pdf format size
        width = width if width < pdf_size[orientation]['w'] else pdf_size[orientation]['w']
        height = height if height < pdf_size[orientation]['h'] else pdf_size[orientation]['h']
        pdf.add_page(orientation=orientation)
        # 1 px = 0.264583 mm (FPDF default is mm)
        pdf.image(imageFile, 0, 0,width,height)
    def randStr(chars = string.ascii_uppercase + string.ascii_lowercase, N=10):
        return ''.join(random.choice(chars) for _ in range(N))

    
    pdf_name = randStr(N=7)
    pdf_path = basic_path+"result_pdfs/"+pdf_name+".pdf"
    print("pdf path.....",pdf_path)
    pdf.output(pdf_path, "F")
    print(len(imagelist))
    
    
    # return send_file(pdf_path, mimetype='application/pdf')
    # with open(pdf_path, "rb") as pdf_file:
    #     encoded_string = base64.b64encode(pdf_file.read())
    # print("string is...............",encoded_string)
    # return "/static/result_pdfs/"+pdf_name+".pdf"
    # return "/static/result_pdfs/FBrzXNF.pdf"
    # return encoded_string
    # return "/static/PHEMW-N-14-118.pdf"
    # return UgrqpXB
    return pdf_name

if __name__ == '__main__':
    app.run(debug=True)