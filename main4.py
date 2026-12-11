
import requests
import pandas as pd

def extract_data(url):
    response = requests.get(url, timeout=30)

    if response.status_code == 200:
        data = response.json()
        # print(data)
    
        id = []
        name = []
        username = []
        email = []
        
        street = []
        suite = []
        city = []
        zipcode = []
        lat = []
        lng = []
        
        phone = []
        website = []
    
        company_name = []
        company_catchPhrase = []
        company_bs = []
        
    
        for info in data:
            user_id=info.get("id")
            user_name=info.get("name")
            user_username=info.get("username")
            user_email=info.get("email")
            
            user_address=info.get("address",{}) 
            user_street=user_address.get("street")
            user_suite=user_address.get("suite")
            user_city=user_address.get("city")
            user_zipcode=user_address.get("zipcode")
            
            user_geo=user_address.get("geo",{})
            user_lat=user_geo.get("lat")
            user_lng=user_geo.get("lng")
            
            user_phone=info.get("phone")
            user_website=info.get("website")
            
            user_company=info.get("company",{})
            user_company_name=user_company.get("name")
            user_company_catchPhrase=user_company.get("catchPhrase")
            user_company_bs=user_company.get("bs")
        
            #Append data to list
        
            id.append(user_id)
            name.append(user_name)
            username.append(user_username)
            email.append(user_email)
            
            street.append(user_street)
            suite.append(user_suite)
            city.append(user_city)
            zipcode.append(user_zipcode)
            lat.append(user_lat)
            lng.append(user_lng)
            
            phone.append(user_phone)
            website.append(user_website)
            
            company_name.append(user_company_name)
            company_catchPhrase.append(user_company_catchPhrase)
            company_bs.append(user_company_bs)
           
        #Dictionary        
        user_data = {
            "id":id,
            "name":name,
            "username":username,
            "email":email,
            "street":street,
            "suite":suite,
            "city":city,
            "zipcode":zipcode,
            "lat":lat,
            "lng":lng,
            "phone":phone,
            "website":website,
            "company_name":company_name,
            "company_catch_Phrase":company_catchPhrase,
            "company_bs":company_bs
        }
        
        df = pd.DataFrame(user_data)
        
        print(df.head())
        
        return df
        
    else:
        print("Request failed:", response.status_code)
        return None
    
    
def clean_data(df):
    #Display dataset info
    print("Original Dataset Shape:", df.shape)
    
    print("Missing Value:")
    print(df.isnull().sum())
    
    #Remove duplicates
    df = df.drop_duplicates(subset=["id"])
    
    #Clean text column
    text_columns = [
        "name",
        "username",
        "email",
        "street",
        "suite",
        "city",
        "zipcode",
        "phone",
        "website",
        "company_name",
        "company_catch_Phrase",
        "company_bs"
    ]
        
    for column in text_columns:
        df[column] = df[column].str.strip()
        
    #Standardize text formatting
    df["name"] = df["name"].str.title()
    df["username"] = df["username"].str.title()
    df["email"] = df["email"].str.lower()
    df["company_name"] = df["company_name"].str.title()
    
    #Convert data types
    df["id"] = pd.to_numeric(df["id"], errors="coerce").astype("Int64")
    
    df["lat"] = pd.to_numeric(df["lat"], errors="coerce")
    df["lng"] = pd.to_numeric(df["lng"], errors="coerce")
    
    #Validate email addresses
    df["valid_email"] = df["email"].str.match(
        r"^[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}$",
        na=False
    )
    
    #Validate phone number
    df["valid_phone"] = df["phone"].str.contains( 
        r"\d",
        na=False
    )
    #Validate geo
    df["valid_geo"] = (
        df["lat"].between(-90, 90) &
        df["lng"].between(-180, 180)
    )
    
    #Check missing value after cleaning
    print("Missing Values after cleaning:")
    print(df.isnull().sum())
    
    #Display cleaned dataset info
    print("Cleaned Dataset Shape:", df.shape)
    
    print("Duplicate Records:")
    print(df.duplicated(subset=["id"]).sum())
    
    print("Cleaned Data Preview:")
    print(df.head())
    
    return df

def load_to_csv(df):
    return df.to_csv("clean_data.csv", index=False)

def main():
    api_url = "https://jsonplaceholder.typicode.com/users"
    
    #Run data extraction
    data = extract_data(api_url)
    
    #Clean data
    clean_df = clean_data(data)
    
    load_to_csv(clean_df)
    print("Data loaded successfully")
    
    return clean_df

if __name__ == "__main__":
    main()


# pip freeze >> requirements.txt

  
    
    
    
    