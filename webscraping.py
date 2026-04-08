import requests 
from flask import Flask,render_template,request, Response

url="https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001?Authorization=CWA-055B00FB-263B-45BF-BE61-2198F4852071"
data=requests.get(url ,verify=False)
data_json=data.json()
location=data_json["records"]["location"]
dic={}
list1=[]
fic2_dic={}
fic3_dic={}
fic4_dic={}
for i in location:
    city=i['locationName']
    fic2_dic[city]=0
    fic3_dic[city]=0
    fic4_dic[city]=0
    for j in range(0,3):
        time1=i['weatherElement'][0]["time"][j]["startTime"]
        time2=i['weatherElement'][0]["time"][j]["endTime"]
        wx8=i['weatherElement'][0]["time"][j]["parameter"]["parameterName"]
        maxT=i['weatherElement'][4]["time"][j]["parameter"]["parameterName"]
        minT=i['weatherElement'][2]["time"][j]["parameter"]["parameterName"]
        ci=i['weatherElement'][3]["time"][j]["parameter"]["parameterName"]
        pop=i['weatherElement'][1]["time"][j]["parameter"]["parameterName"]
        if fic2_dic[city]==0:
            if int(pop)>=50:
                fic2_dic[city]=1
        if fic3_dic[city]==0:
            if int(maxT)>=28:
                fic3_dic[city]=1
        if fic4_dic[city]==0:
            if int(minT)<=16:
                fic4_dic[city]=1
        list1.append(f"{time1} ~ {time2}\n天氣狀況 : {wx8}、{ci}\n，最低溫度 : {minT}，最高溫度 : {maxT}\n，降雨機率 : {pop}%")
    dic[city]=list1
    list1=[]

def fic(n):
    for i in n:
        yield f"<p style='font-size:24px;'>{i}<br></p>"
def fic2(x):#x是縣市
    if fic2_dic[x]==1:
        return "<p style='font-size:24px; color:red'>注意:下雨機率大，記得帶雨具<br></p>"
    else:
        return ""
def fic3(x):#x是縣市
    if fic3_dic[x]==1:
        return "<p style='font-size:24px; color:red'>注意:天氣熱，記得擦防曬<br></p>"
    else:
        return ""
def fic4(x):#x是縣市
    if fic4_dic[x]==1:
        return "<p style='font-size:24px; color:red'>注意:天氣冷，記得穿保暖衣物<br></p>"
    else:
        return ""
app = Flask(__name__)
@app.route("/")           
def home():              
    return render_template("first.html")   
@app.route("/city1",methods=["post"])
def city1():
    def generate():
        yield from fic(dic["基隆市"])  
        yield fic2("基隆市")
        yield fic3("基隆市")
        yield fic4("基隆市")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city2",methods=["post"])
def city2():
    def generate():
        yield from fic(dic["臺北市"])  
        yield fic2("臺北市")
        yield fic3("臺北市")
        yield fic4("臺北市")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city3",methods=["post"])
def city3():
    def generate():
        yield from fic(dic["新北市"])  
        yield fic2("新北市")
        yield fic3("新北市")
        yield fic4("新北市")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city4",methods=["post"])
def city4():
    def generate():
        yield from fic(dic["桃園市"])  
        yield fic2("桃園市")
        yield fic3("桃園市")
        yield fic4("桃園市")
    return Response(generate(), content_type="text/html; charset=utf-8")  

@app.route("/city5",methods=["post"])
def city5():
    def generate():
        yield from fic(dic["新竹縣"])  
        yield fic2("新竹縣")
        yield fic3("新竹縣")
        yield fic4("新竹縣")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city6",methods=["post"])
def city6():
    def generate():
        yield from fic(dic["新竹市"])  
        yield fic2("新竹市")
        yield fic3("新竹市")
        yield fic4("新竹市")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city7",methods=["post"])
def city7():
    def generate():
        yield from fic(dic["苗栗縣"])  
        yield fic2("苗栗縣")
        yield fic3("苗栗縣")
        yield fic4("苗栗縣")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city8",methods=["post"])
def city8():
    def generate():
        yield from fic(dic["臺中市"])  
        yield fic2("臺中市")
        yield fic3("臺中市")
        yield fic4("臺中市")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city9",methods=["post"])
def city9():
    def generate():
        yield from fic(dic["彰化縣"])  
        yield fic2("彰化縣")
        yield fic3("彰化縣")
        yield fic4("彰化縣")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city10",methods=["post"])
def city10():
    def generate():
        yield from fic(dic["南投縣"])  
        yield fic2("南投縣")
        yield fic3("南投縣")
        yield fic4("南投縣")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city11",methods=["post"])
def city11():
    def generate():
        yield from fic(dic["雲林縣"])  
        yield fic2("雲林縣")
        yield fic3("雲林縣")
        yield fic4("雲林縣")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city12",methods=["post"])
def city12():
    def generate():
        yield from fic(dic["嘉義縣"])  
        yield fic2("嘉義縣")
        yield fic3("嘉義縣")
        yield fic4("嘉義縣")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city13",methods=["post"])
def city13():
    def generate():
        yield from fic(dic["嘉義市"])  
        yield fic2("嘉義市")
        yield fic3("嘉義市")
        yield fic4("嘉義市")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city14",methods=["post"])
def city14():
    def generate():
        yield from fic(dic["臺南市"])  
        yield fic2("臺南市")
        yield fic3("臺南市")
        yield fic4("臺南市")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city15",methods=["post"])
def city15():
    def generate():
        yield from fic(dic["高雄市"])  
        yield fic2("高雄市")
        yield fic3("高雄市")
        yield fic4("高雄市")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city16",methods=["post"])
def city16():
    def generate():
        yield from fic(dic["屏東縣"])  
        yield fic2("屏東縣")
        yield fic3("屏東縣")
        yield fic4("屏東縣")
    return Response(generate(), content_type="text/html; charset=utf-8")  
@app.route("/city17",methods=["post"])
def city17():
    def generate():
        yield from fic(dic["宜蘭縣"])  
        yield fic2("宜蘭縣")
        yield fic3("宜蘭縣")
        yield fic4("宜蘭縣")
    return Response(generate(), content_type="text/html; charset=utf-8")
@app.route("/city18",methods=["post"])
def city18():
    def generate():
        yield from fic(dic["花蓮縣"])  
        yield fic2("花蓮縣")
        yield fic3("花蓮縣")
        yield fic4("花蓮縣")
    return Response(generate(), content_type="text/html; charset=utf-8")
@app.route("/city19",methods=["post"])
def city19():
    def generate():
        yield from fic(dic["臺東縣"])  
        yield fic2("臺東縣")
        yield fic3("臺東縣")
        yield fic4("臺東縣")
    return Response(generate(), content_type="text/html; charset=utf-8")
@app.route("/city20",methods=["post"])
def city20():
    def generate():
        yield from fic(dic["澎湖縣"])  
        yield fic2("澎湖縣")
        yield fic3("澎湖縣")
        yield fic4("澎湖縣")
    return Response(generate(), content_type="text/html; charset=utf-8")
@app.route("/city21",methods=["post"])
def city21():
    def generate():
        yield from fic(dic["連江縣"])  
        yield fic2("連江縣")
        yield fic3("連江縣")
        yield fic4("連江縣")
    return Response(generate(), content_type="text/html; charset=utf-8")

if __name__=="__main__":
    app.run()