import requests
import time
import json

from bs4 import BeautifulSoup

# read user and password from file
f = open('D:/Projects/Dedieu Demo/backend/userpass.txt',"r")
user = f.readline().strip()
passw = f.readline().strip()

print(user)
print(passw)


baseurl = "https://portal.ctdb.hcmus.edu.vn/login"

targeturl = "https://portal.ctdb.hcmus.edu.vn/sinh-vien/ket-qua-dkhp"

#static headers
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0"
}

# get webpage from server
s = requests.Session()

def getToken():
    cookies = s.cookies.get_dict();
    if ".DOTNETNUKE"  in cookies  : return True 
    else : return False
    
def buildPayload(WebUrl):
    r = s.get(WebUrl,headers= headers)

    print (r.status_code)
    soup = BeautifulSoup(r.text,"html.parser")

    try:
        dnnvar = soup.find("input",{"name": "__dnnVariable"})["value"]
        if dnnvar != None : print("found dnnvar")
        
        viewstategen = soup.find("input",{"name": "__VIEWSTATEGENERATOR"})["value"]
        if viewstategen != None :print("found viewstategen")
        else : print("viewstategenerator not found")
        
        # We add ["value"] to actually extract the string from the HTML element
        viewstate = soup.find("input", {"name": "__VIEWSTATE"})["value"]
        if viewstate != None : print("Successfully grabbed __VIEWSTATE")
        
        eventvalidation = soup.find("input",{"name": "__EVENTVALIDATION"})["value"]
        if (eventvalidation != None) : print("Successfully found event validation")
        
        # Sometimes this is by ID, sometimes by Name. We'll try ID first based on standard DNN sites.
        token_element = soup.find("input", {"name": "__RequestVerificationToken"})
        token = token_element["value"] if token_element else "Not Found"
        print(f"Verification Token status: {'Found' if token != 'Not Found' else 'Missing'}")
    except TypeError as e:
        print("Error: Could not find one or more required tokens on the page.")
        


# build the payload

    payloads = {
        "dnn$ctr$Login$Login_DNN$txtUsername": user,
        "dnn$ctr$Login$Login_DNN$txtPassword": passw,
        "__VIEWSTATEENCRYPTED": "",
        "__dnnVariable": dnnvar,
        "__VIEWSTATEGENERATOR": viewstategen,
        "__VIEWSTATE": viewstate,
        "__EVENTVALIDATION": eventvalidation,
        "__RequestVerificationToken": token,

        "__EVENTTARGET": "dnn$ctr$Login$Login_DNN$cmdLogin",
        "__EVENTARGUMENT": "",
    }
    return payloads
    # parse html to get viewstate and unique token

    
while True:  
    
    
    if getToken() == False:

        
        payloads = buildPayload(baseurl)
       
        

        # Send the login request with custom fake agent

        r1 = s.post("https://portal.ctdb.hcmus.edu.vn/Login?returnurl=/",data = payloads,headers = headers)
        print(r1.status_code)


        
        
    else  :
        test = s.get(targeturl, headers= headers)
        print (test.status_code)
        
        payloaddict = [
             {
                "action": "checkManager",
                "data" : None
            },
             {
                "action": "loadHocKy",
                "data" : ""
            },
             {
                "action": "getSVInfo",
                "data": ""
            },
            {
                "action": "loadKetQuaDKHP",
                "data": json.dumps({ "MSSV" : "23127416",
                                    "MaHK" : 65
                    
                })
            }
        ]
        headers_post = headers.copy()
        headers_post.update({   
            "X-Requested-With": "XMLHttpRequest",
            "X-OFFICIAL-REQUEST": "TRUE", 
            
        })
        for a in range(0,4):
            action_val = payloaddict[a]["action"]
            data_val = payloaddict[a]["data"]
            
            if data_val is None:
                data_val = "null"
                
            multipart_payload = {
                "action": (None, action_val),
                "data": (None, data_val)
            }
            
            r2 = s.post ("https://portal.ctdb.hcmus.edu.vn/sinh-vien/ket-qua-dkhp", headers= headers_post,files = multipart_payload)
            print(r2.status_code)
            if a == 3 : print(r2.text)
        # payload = {
        #     "action": "loadKetQuaDKHP",
        #     "data": json.dumps({ "MSSV" : "23127416",
        #                         "MaHK" : 65
                
        #     })
        # }
        # r2 = s.post("https://portal.ctdb.hcmus.edu.vn/sinh-vien/ket-qua-dkhp",headers = headers,allow_redirects=True, data = payload)
       
        # print(r2.url)
        # print(r2.status_code)
        time.sleep(30)
        

f.close()
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------
# import requests
# from bs4 import BeautifulSoup

# with open('D:/Projects/Dedieu Demo/backend/userpass.txt', "r") as f:
#     user = f.readline().strip()
#     passw = f.readline().strip()
# baseurl = "https://portal.ctdb.hcmus.edu.vn/Login?returnurl=/"

# s = requests.Session()

# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0"
# }

# # 1. GET login page
# r = s.get(baseurl , headers=headers)

# soup = BeautifulSoup(r.text, "html.parser")

# viewstate = soup.find("input", {"name": "__VIEWSTATE"})["value"]
# eventvalidation = soup.find("input", {"name": "__EVENTVALIDATION"})["value"]

# token_elem = soup.find("input", {"name": "__RequestVerificationToken"})
# token = token_elem["value"] if token_elem else None

# # 2. build payload
# payload = {
#     "dnn$ctr$Login$Login_DNN$txtUsername": user,
#     "dnn$ctr$Login$Login_DNN$txtPassword": passw,
#     "__VIEWSTATE": viewstate,
#     "__EVENTVALIDATION": eventvalidation,
#     "__EVENTTARGET": "dnn$ctr$Login$Login_DNN$cmdLogin",
#     "__EVENTARGUMENT": "",
#     "__RequestVerificationToken": ""
# }

# if token:
#     payload["__RequestVerificationToken"] = token

# # 3. POST login
# headers_post = headers.copy()
# headers_post.update({
#     "Referer": baseurl,
#     "Origin": "https://portal.ctdb.hcmus.edu.vn"
# })

# r2 = s.post(baseurl, data=payload, headers=headers_post)


# print("login status:", r2.status_code)
# print("cookies:", s.cookies.get_dict())



# # 4. test page
# r3 = s.get("https://portal.ctdb.hcmus.edu.vn/sinh-vien/ket-qua-dkhp")
# print(r3.text)
# print("final url:", r3.url)
# print(r3.status_code)