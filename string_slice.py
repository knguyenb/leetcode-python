url = 'https://coreyms.com'
print(url)

#reverse the url
print(url[::-1])

#get top level domain
print(url[-4::])

#print url without https://
print(url[8::])

#print url without https:// or the top level domain 
print(url[8:-4:1])
