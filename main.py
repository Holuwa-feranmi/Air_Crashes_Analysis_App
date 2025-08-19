import pandas as pd 
import streamlit as st 
import altair as alt

@st.cache_data
def load_data():
    df = pd.read_csv("AirCrachesAnalysis.csv")

    # changing the month column to month name
    df = df.rename(columns={"Month" : "Month Name"})

    # changing the Country/Region column to Country name
    df = df.rename(columns={"Country/Region" : "Country"})

    # creating the Month column
    df["Month"] = pd.to_datetime(df["Month Name"], format='%B', errors="coerce").dt.month

    # Now i want to merge (Year, Month, and Day) to form Date
    df["Date"] = pd.to_datetime(df[["Year", "Month", "Day"]], errors="coerce")

    # Since i have null values in my country column...was trying to repalce the null and the irrelevant values Not Specified

    irrelevant_values = [
         '', ' ', '  ', "'-", '10', '100', '110', '116', '18', '325', '570', '800', 'Aaland', 'Aargau', 'Africa', 'Aichi', 'Air', 'Airlines',
    'Arizona', 'Airzona', 'Alberta', 'Algarve', 'Channel', 'Lowa', 'Mt', 'N', 'Chechnya', 'Argyll','Ayrshire', 'Azores', 'Azuay', 'BC',  'Besar',
    'Biafra', 'Bias', 'Black', 'British', 'Buea', 'Cape', 'Cargo', 'Central', 'FL', 'Inner', 'El', 'East', 'DR', 'De', 'de', 'Da', 'D.C.Capital', 'D.C.Air',
    'Crete', 'Corsica', 'Cook', 'Cocos', 'Cheshire', 'N/A', 'NE', 'near', 'North', 'Northern', 'Northwest', 'NSW', 'NWT', 'NYUS', 'off', 'OLD', 'ON', 'PE', 
    'PQ', 'QC', 'Qld.', 'Quebec', 'Queens', 'Queesland', 'SC', 'WYUS', 'West', 'The', 'Sri', 'New', 'St.', 'South-West', 'South', 'SK', 'Saint', 'Saskatchewan', 'Stirlingshire'
    ]
    df["Country"] = df["Country"].replace(irrelevant_values, "Not Specified")
    df["Country"] = df["Country"].fillna("Not Specified")

    # Replacing the country with wrong spelling with the right spelling
    country_corrections = {
    'Alaska': 'United States', ' Alaska': 'United States', 'Alaksa': 'United States', 'Alabama': 'United States', 'California': 'United States', 'Chicago': 'United States',
    'Idaho': 'United States', 'Illinois': 'United States', 'Kent': 'United States', 'Kansas': 'United States', 'Kentucky': 'United States', 'Louisinana': 'United States', 'Maine': 'United States',
    'Maryland': 'United States', 'Massachusetts': 'United States', 'Michigan': 'United States', 'Minnesota': 'United States', 'Oklahoma': 'United States', 'Oregan': 'United States', 'Tennesee': 'United States',
    'Tennessee': 'United States', 'Texas': 'United States', 'United': 'United States', 'Utah': 'United States', 'Mississippi': 'United States', 'Missouri': 'United States', 'Wyoming': 'United States', 'Wisconsin': 'United States',
    'Washington': 'United States', 'Virginia': 'United States', 'Virgin': 'United States', 'Vera': 'United States', 'Ohio': 'United States', 'Nevada': 'United States', 'Vermont': 'United States', 'Colorado': 'United States',
    'Coloado': 'United States', 'Florida?': 'United States', 'Indiana': 'United States', 'Austalila': 'Australia', 'Austrailia': 'Australia', 'Australlia': 'Australia', 'USA': 'United States', 'US': 'United States',
    'UK': 'United Kingdom','Britain': 'United Kingdom', 'England': 'United Kingdom', 'Scotland': 'United Kingdom','London': 'United Kingdom', 'Wales': 'United Kingdom', 'USSR': 'Russia', 'Soviet Union': 'Russia',
    'West Germany': 'Germany', 'East Germany': 'Germany', 'Beni': 'Benin', 'Brazil Amazonaves': 'Brazil','Brazil Loide': 'Brazil', 'Bugaria': 'Bulgaria', 'Calabria': 'Italy', 'Cameroons': 'Cameroon', 'Quebec': 'Canada',
    'Manitoba': 'Canada','Nunavut': 'Canada','China?': 'China','Corsica': 'France', 'French': 'France','Costa': 'Costa Rica', 'Democratic': 'Denmark', 'India Pawan': 'India', 'Zaire': 'Congo', 'Yugosalvia': 'Yugoslavia',
    'Norway CHC': 'Norway', 'Sarawak': 'Malaysia', 'Spain Moron': 'Spain', 'Terceira': 'Portugal', 'Canary': 'Spain', 'AKAlaska': 'United States', 'Afghanstan': 'Afghanistan', 'Alakska': 'United States', 'American': 'United States', ' NWT Canada': 'Canada',
    }
    df["Country"] = df["Country"].replace(country_corrections)

    # Creating a Continent column 

    continent = {
    # North America
    'United States': 'North America',
    'Canada': 'North America',
    'Mexico': 'North America',
    'Guatemala': 'North America',
    'Belize': 'North America',
    'Honduras': 'North America',
    'El Salvador': 'North America',
    'Nicaragua': 'North America',
    'Costa Rica': 'North America',
    'Panama': 'North America',
    'Cuba': 'North America',
    'Jamaica': 'North America',
    'Haiti': 'North America',
    'Dominican Republic': 'North America',
    'Bahamas': 'North America',
    
    # South America
    'Brazil': 'South America',
    'Argentina': 'South America',
    'Chile': 'South America',
    'Peru': 'South America',
    'Colombia': 'South America',
    'Venezuela': 'South America',
     'Ecuador': 'South America',
    'Bolivia': 'South America',
    'Paraguay': 'South America',
    'Uruguay': 'South America',
    'Guyana': 'South America',
    'Suriname': 'South America',
    
    # Europe
    'United Kingdom': 'Europe',
    'Germany': 'Europe',
    'France': 'Europe',
    'Italy': 'Europe',
    'Spain': 'Europe',
    'Portugal': 'Europe',
    'Netherlands': 'Europe',
    'Belgium': 'Europe',
    'Switzerland': 'Europe',
    'Austria': 'Europe',
    'Norway': 'Europe',
    'Sweden': 'Europe',
    'Denmark': 'Europe',
    'Finland': 'Europe',
    'Russia': 'Europe',  
    'Poland': 'Europe',
    'Czech Republic': 'Europe',
    'Slovakia': 'Europe',
    'Hungary': 'Europe',
    'Romania': 'Europe',
     'Bulgaria': 'Europe',
    'Greece': 'Europe',
    'Yugoslavia': 'Europe',
    'Croatia': 'Europe',
    'Serbia': 'Europe',
    'Bosnia': 'Europe',
    'Slovenia': 'Europe',
    'Ukraine': 'Europe',
    'Belarus': 'Europe',
    'Ireland': 'Europe',
    'Iceland': 'Europe',
    
    # Asia
    'China': 'Asia',
    'India': 'Asia',
    'Japan': 'Asia',
    'South Korea': 'Asia',
    'North Korea': 'Asia',
    'Thailand': 'Asia',
    'Vietnam': 'Asia',
    'Malaysia': 'Asia',
    'Singapore': 'Asia',
    'Indonesia': 'Asia',
    'Philippines': 'Asia',
    'Myanmar': 'Asia',
    'Cambodia': 'Asia',
    'Laos': 'Asia',
    'Nepal': 'Asia',
    'Bangladesh': 'Asia',
    'Pakistan': 'Asia',
    'Afghanistan': 'Asia',
    'Iran': 'Asia',
    'Iraq': 'Asia',
    'Saudi Arabia': 'Asia',
    'Turkey': 'Asia',
    'Israel': 'Asia',
    'Jordan': 'Asia',
    'Syria': 'Asia',
    'Lebanon': 'Asia',
    
    # Africa
    'Nigeria': 'Africa',
    'South Africa': 'Africa',
    'Kenya': 'Africa',
    'Ethiopia': 'Africa',
    'Ghana': 'Africa',
    'Egypt': 'Africa',
    'Morocco': 'Africa',
    'Algeria': 'Africa',
    'Tunisia': 'Africa',
    'Libya': 'Africa',
    'Sudan': 'Africa',
    'Uganda': 'Africa',
    'Tanzania': 'Africa',
    'Zambia': 'Africa',
    'Zimbabwe': 'Africa',
     'Botswana': 'Africa',
    'Namibia': 'Africa',
    'Angola': 'Africa',
    'Congo': 'Africa',
    'Cameroon': 'Africa',
    'Benin': 'Africa',
    'Somalia': 'Africa',
    
    # Oceania
    'Australia': 'Oceania',
    'New Zealand': 'Oceania',
    'Papua New Guinea': 'Oceania',
    'Fiji': 'Oceania',
    
    # Special cases
    'Not Specified': 'Not Specified'
    }
    df["Continent"] = df["Country"].map( continent)

    df['Continent'] = df['Continent'].fillna('Not Specify')


    # Cleaning the Aircraft Manufacturer columns
    # to remove extral or mineanless spaces
    df['Aircraft Manufacturer'] = df['Aircraft Manufacturer'].str.strip()  

    # Step 2: Replace non-valid entries with NaN or "Not Specified"
    problematic_entries = ['??', '?VH', '?NC21V', 'Unknown /', 'C', 'UH', 'DC', 'PA', 'VC', '?139', '?VP', '?42', '']
    df['Aircraft Manufacturer'] = df['Aircraft Manufacturer'].replace(problematic_entries, 'Not Specified')

    # Step 3: Create comprehensive manufacturer corrections dictionary
    manufacturer_corrections = {
    # Douglas variations
    'Doublas': 'Douglas',
    'MD Douglas': 'McDonnell Douglas',
    
    # De Havilland variations
    'De Havilland': 'de Havilland',
    'de Hvilland 89A Dragon': 'de Havilland',
    'de Havilland  Canada': 'de Havilland Canada',
    'de Havilland DH106 Comet': 'de Havilland',
    'de Havilland DH.80 Puss': 'de Havilland',
    
    # Cessna - remove specific models
    'Cessna 208B Caravan': 'Cessna',
    'Cessna  208B Grand': 'Cessna',
    'Cessna 208 Grand': 'Cessna',
    'Cessna 208B Grand': 'Cessna',
    'Cessna 208B Caravan I Super': 'Cessna',
    'Cessna  501': 'Cessna',
    
    # Boeing variations
    'Boeing 377 Stratocruiser': 'Boeing',
    'Boeing Vertol CH47C': 'Boeing Vertol',
    'Boeing Vertol CH47B': 'Boeing Vertol',
    'Boeing Vertol': 'Boeing',
    
    # Lockheed variations - remove specific models
    'Lockheed 14': 'Lockheed',
    'Lockheed 18': 'Lockheed',
    'Lockheed 14 Super': 'Lockheed',
    'Lockheed 749A': 'Lockheed',
    'Lockheed 188C': 'Lockheed',
    'Lockheed 188A': 'Lockheed',
    'Lockheed 1049H Super': 'Lockheed',
    'Lockheed 1049G Super': 'Lockheed',
    'Lockheed Hudson': 'Lockheed',
    'Lockheed Super': 'Lockheed',
    'Lockheed 10': 'Lockheed',
    'Lockheed 10 Electra': 'Lockheed',
    'Lockheed 10B': 'Lockheed',
    'Lockheed 10E': 'Lockheed',
    'Lockheed 9': 'Lockheed',
    'Lockheed Orion 9E Explorer float': 'Lockheed',
    'Lockheed 5': 'Lockheed',
    'Lockheed Vega': 'Lockheed',
    'Lockheed Martin': 'Lockheed',
    
    # Embraer variations
    'Embraer 110EJ Band./Embraer 110P': 'Embraer',
    'Embraer/Piper': 'Embraer',
    'Embraer 110P1': 'Embraer',
    'Embraer 120ER': 'Embraer',
    'Embraer 110': 'Embraer',
    'Embraer 120': 'Embraer',
    
    # Fokker variations
    'Fokker FG': 'Fokker',
    
    # Vickers variations - clean up specific models
    'Vickers Vanguard': 'Vickers',
    'Vickers Viscount': 'Vickers',
    'Vickers 610 Viking': 'Vickers',
    'Vickers Viking 1B & Soviet': 'Vickers',
    'Vickers Valetta': 'Vickers',
    'Vickers Wellington': 'Vickers',
    'Vickers 757': 'Vickers',
    'Vickers 804': 'Vickers',
    'Vickers 634 Viking': 'Vickers',
    'Vickers 815': 'Vickers',
    'Vickers 708': 'Vickers',
    'Vickers Viscount 827 / Fokker': 'Vickers',
    'Vickers Viscount 764': 'Vickers',
    'Vickers Viking': 'Vickers',
    
    # Antonov variations
    'AeroflotL5057': 'Antonov',  # Seems to be a misplaced Antonov identifier
    
    # Avro variations
    'Avro 685 York': 'Avro',
    'Avro Shackleton': 'Avro',
    'Avro 691 Lancastrian': 'Avro',
    'Avro 688 Super': 'Avro',
    'Avro Lancaster': 'Avro',
    'Avro  685 York': 'Avro',
    
    # Bell variations
    'Bell 212FAC': 'Bell',
    'Bell 205': 'Bell',
    'Bell 206B': 'Bell',
    'Bell Huey': 'Bell',
    
    # British Aerospace variations
    'British Aerospace BAe': 'British Aerospace',
    
    # Consolidated variations
    'Consolidated Canso': 'Consolidated',
    
    # Curtiss variations
    'Curtis': 'Curtiss',  # Typo fix
    'Curtiss C': 'Curtiss',
    
    # Dassault variations
    'Dassault Falcon': 'Dassault',
    
    # Dornier - remove specific model
    'Eurocopter Deutschland': 'Eurocopter',
    
    # Let variations
    'Let 410UVP': 'Let',
    'Let 410UVP Turbojet / Tupolev': 'Let',
    'LET 410M': 'Let',
    
    # Learjet variations
    'Gates Learjet': 'Learjet',
    
    # Mi/Mil variations
    'Mi': 'Mil',
    'Mil Mi 8T': 'Mil',
    
    # Piper variations
    'Piper Aerostar 601 / Bell 412SPN3645D /': 'Piper',
    'Piper Navajo': 'Piper',
    
    # Pilatus variations
    'Pilatus Britten Norman': 'Pilatus',
    
    # Sikorsky variations
    'Sikorsky S43 (flying': 'Sikorsky',
    
    # Sud Aviation variations
    'Sud Aviation Caravelle': 'Sud Aviation',
    'Sud Aviation SE 210 Caravelle': 'Sud Aviation',
    'Sud': 'Sud Aviation',
    
    # Swearingen variations
    'Swearingen SA227AC Metroliner': 'Swearingen',
    'Swearingen SA.227AC Metro': 'Swearingen',
    'Swearingen SA.227AC Metro': 'Swearingen',
    
    # Specific aircraft that should be cleaned
    'Hadley Page 137Jetstream I / Cessna 206N11360 /': 'Handley Page',
    'B17G Flying': 'Boeing',
    'Catalina Flying': 'Consolidated',
    'Supermarine Stranraer (flying': 'Supermarine',
    'Beechcraft C99 / Rockwell': 'Beechcraft',
    'Short Sandringham (flying': 'Short',
    'Short Sandringham 5 (flying': 'Short',
    'Short S23 \'C\' Class flying': 'Short',
    'Latecoere 631 (flying': 'Latecoere',
    'Latécoère 23 (flying': 'Latecoere',
    'Latécoère 300 (float': 'Latecoere',
    'Avro 691 Lancastrian (flying': 'Avro',
    
    # Other variations
    'Aerospatiale AS350 Eurocopter': 'Aerospatiale',
    'Aerospatiale Caravelle': 'Aerospatiale',
    'Aerocomp Comp Air': 'Aerocomp',
    'Bristol Britannia': 'Bristol',
    'Bristol 170 Freighter': 'Bristol',
    'Bristol 170': 'Bristol',
    'Bristol 175 Britannia': 'Bristol',
    'Bristol 28': 'Bristol',
    'Eurocopter EC225LP Super Puma M2+': 'Eurocopter',
    'Eurocopter AS 332L2 Super Puma': 'Eurocopter',
    'Grumman G73T Turbo': 'Grumman',
    'Hawker Siddeley Trident': 'Hawker Siddeley',
    'Hindustan Aeronautics 748': 'Hindustan Aeronautics',
    'Martin PBM': 'Martin',
    'Stinson Model': 'Stinson',
    
    # Handle some mysterious entries
    '"Swallow': 'Swallow',
    'Swallow?"': 'Swallow',
    'Harbin Yunshuji': 'Harbin',
    'Yunshuji': 'Harbin',
    
    # Blériot variations
    'Blériot Spad': 'Blériot',
    }
    # Apply corrections
    df['Aircraft Manufacturer'] = df['Aircraft Manufacturer'].replace(manufacturer_corrections)


    # Creating an aircraft manufacturer category By Aircraft Type Specialization for easy analysis:
    #categorizing them into(Large commercial, Regional, General Aviation, Helicopter, Military/Historical,Soviet/Eastern Bloc

    manufacturer_type_category = {
    # Large commercial aircraft
    'Boeing': 'Large Commercial',
    'Airbus': 'Large Commercial',
    'McDonnell Douglas': 'Large Commercial',
    'Douglas': 'Large Commercial',
    'Lockheed': 'Large Commercial',
    'Convair': 'Large Commercial',
    
    # Regional/Smaller aircraft
    'Embraer': 'Regional',
    'ATR': 'Regional',
    'de Havilland Canada': 'Regional',
    'Fokker': 'Regional',
    'Let': 'Regional',
    'Saab': 'Regional',
    
    # General Aviation/Small aircraft
    'Cessna': 'General Aviation',
    'Piper': 'General Aviation',
    'Beechcraft': 'General Aviation',
    'Learjet': 'General Aviation',
    
    # Helicopters
    'Bell': 'Helicopter',
    'Sikorsky': 'Helicopter',
    'Eurocopter': 'Helicopter',
    'Mil': 'Helicopter',
    
    # Military/Historical
    'Curtiss': 'Military/Historical',
    'Grumman': 'Military/Historical',
    'Consolidated': 'Military/Historical',
    'Junkers': 'Military/Historical',
    'Messerschmitt': 'Military/Historical',
    
    # Soviet/Eastern Bloc
    'Antonov': 'Soviet/Eastern Bloc',
    'Ilyushin': 'Soviet/Eastern Bloc',
    'Tupolev': 'Soviet/Eastern Bloc',
    'Yakovlev': 'Soviet/Eastern Bloc',
    
    'Not Specified': 'Not Specified',
    }
    df['Manufacturer_Category'] = df['Aircraft Manufacturer'].map(manufacturer_type_category)
    df['Manufacturer_Category'] = df['Manufacturer_Category'].fillna('Not Specify')


    # Cleaning the Aircraft column

    # Remove extra spaces
    df['Aircraft'] = df['Aircraft'].str.strip()
    # Replace Non-valid entries
    non_valid_entries = ['??', '?NC21V', '?VH  TAT', 'Unknown / Unknown?', 'C  47(DC', '"Swallow', 'Swallow?"']
    df['Aircraft'] = df['Aircraft'].replace(non_valid_entries, 'Not Specified')  
    
    df['Aircraft'] = df['Aircraft'].str.replace(r'\s*\(\?\)', '', regex=True)

    # Manual replacing of values  for specific aircraft
    aircraft_corrections = {
    # Boeing variations
    'Boeing B 707': 'Boeing 707',
    'Boeing B 727': 'Boeing 727', 
    'Boeing B 737': 'Boeing 737',
    'Boeing B 747': 'Boeing 747',
    'Boeing B 757': 'Boeing 757',
    'Boeing B 767': 'Boeing 767',
    'Boeing B 777': 'Boeing 777',
    'Boeing KC': 'Boeing KC-135',
    'Boeing CH': 'Boeing CH-47',
    'Boeing 40': 'Boeing 40',
    'Boeing 377': 'Boeing 377',
    'Boeing 707': 'Boeing 707',
    'Boeing 720': 'Boeing 720',
    'Boeing 727': 'Boeing 727',
    'Boeing 737': 'Boeing 737',
    'Boeing 747': 'Boeing 747',
    'Boeing 777': 'Boeing 777',
    'Boeing Vertol CH47C': 'Boeing CH-47',
    'Boeing Vertol CH47B': 'Boeing CH-47',
    'Boeing Vertol CH': 'Boeing CH-47',
    
    # Douglas variations
    'Doublas Dc': 'Douglas DC-3',
    'Douglas C': 'Douglas C-47',
    'Douglas DC': 'Douglas DC-3',
    'Douglas C 47': 'Douglas C-47',
    'Douglas C 47A': 'Douglas C-47',
    'Douglas C 47B': 'Douglas C-47',
    'Douglas C 47C': 'Douglas C-47',
    'Douglas C 47D': 'Douglas C-47',
    'Douglas DC 2': 'Douglas DC-2',
    'Douglas DC 3': 'Douglas DC-3',
    'Douglas DC 4': 'Douglas DC-4',
    'Douglas DC 6': 'Douglas DC-6',
    'Douglas DC 6A': 'Douglas DC-6',
    'Douglas DC 6B': 'Douglas DC-6',
    'Douglas DC 7': 'Douglas DC-7',
    'Douglas DC 8': 'Douglas DC-8',
    'Douglas DC 9': 'Douglas DC-9',
    'Douglas C 54': 'Douglas C-54',
    'Douglas C 54A': 'Douglas C-54',
    'Douglas C 54B': 'Douglas C-54',
    'Douglas C 54D': 'Douglas C-54',
    'Douglas C 118A': 'Douglas C-118',
    'Douglas C 124C': 'Douglas C-124',
    'MD Douglas DC': 'McDonnell Douglas DC-9',
    
    # McDonnell Douglas
    'McDonnell Douglas DC': 'McDonnell Douglas DC-9',
    'McDonnell Douglas MD': 'McDonnell Douglas MD-80',
    'McDonnell Douglas DC 8': 'McDonnell Douglas DC-8',
    'McDonnell Douglas DC 9': 'McDonnell Douglas DC-9',
    'McDonnell Douglas DC 10': 'McDonnell Douglas DC-10',
    'McDonnell Douglas MD 11': 'McDonnell Douglas MD-11',
    'McDonnell Douglas MD 82': 'McDonnell Douglas MD-82',
    'McDonnell Douglas MD 90': 'McDonnell Douglas MD-90',
    
    # Lockheed variations
    'Lockheed C': 'Lockheed C-130',
    'Lockheed L': 'Lockheed L-1011',
    'Lockheed 10': 'Lockheed L-10',
    'Lockheed 14': 'Lockheed L-14',
    'Lockheed 18': 'Lockheed L-18',
    'Lockheed Hudson': 'Lockheed Hudson',
    'Lockheed P': 'Lockheed P-3',
    'Lockheed 749A': 'Lockheed L-749',
    'Lockheed 1049G': 'Lockheed L-1049',
    'Lockheed 1049H': 'Lockheed L-1049',
    'Lockheed 1011': 'Lockheed L-1011',
    'Lockheed Martin L': 'Lockheed L-100',
    
    # Antonov variations
    'Antonov AN': 'Antonov An-24',
    'Antonov An': 'Antonov An-24',
    'Antonov 12': 'Antonov An-12',
    'Antonov 26': 'Antonov An-26',
    'Antonov 28': 'Antonov An-28',
    'Antonov 32': 'Antonov An-32',
    'Antonov 74': 'Antonov An-74',
    
    # Ilyushin variations
    'Ilyushin IL': 'Ilyushin Il-18',
    'Ilyushin Il': 'Ilyushin Il-18',
    
    # Tupolev variations
    'Tupolev TU': 'Tupolev Tu-154',
    'Tupolev Tu': 'Tupolev Tu-154',
    'Tupolev 134A': 'Tupolev Tu-134',
    'Tupolev 154B': 'Tupolev Tu-154',
    'Tupolev 154M': 'Tupolev Tu-154',
    
    # De Havilland variations
    'de Havilland Canada DHC': 'de Havilland DHC-6',
    'de Havilland DHC': 'de Havilland DHC-6',
    'De Havilland DH': 'de Havilland DH-114',
    'de Havilland DH': 'de Havilland DH-114',
    'de Hvilland': 'de Havilland Dragon Rapide',
    
    # Fokker variations
    'Fokker F': 'Fokker F-27',
    'Fokker FG': 'Fokker F.VII',
    
    # Vickers variations
    'Vickers Viscount': 'Vickers Viscount',
    'Vickers Viking': 'Vickers Viking',
    'Vickers 634': 'Vickers Viking',
    'Vickers 610': 'Vickers Viking',
    'Vickers 708': 'Vickers Viscount',
    'Vickers 745': 'Vickers Viscount',
    'Vickers 757': 'Vickers Viscount',
    'Vickers 764': 'Vickers Viscount',
    'Vickers 785': 'Vickers Viscount',
    'Vickers 804': 'Vickers Viscount',
    'Vickers 812': 'Vickers Viscount',
    'Vickers 815': 'Vickers Viscount',
    'Vickers 827': 'Vickers Viscount',
    
    # Curtiss variations
    'Curtis C': 'Curtiss C-46',
    'Curtiss C': 'Curtiss C-46',
    'Curtiss JN': 'Curtiss JN-4',
    
    # Airbus variations
    'Airbus A300B4': 'Airbus A300',
    'Airbus A300F': 'Airbus A300',
    'Airbus A320': 'Airbus A320',
    'Airbus A330': 'Airbus A330',
    'Airbus A340': 'Airbus A340',
    
    # Other aircraft
    'Cessna 172': 'Cessna 172',
    'Cessna 177': 'Cessna 177',
    'Cessna 185': 'Cessna 185',
    'Cessna 208B': 'Cessna 208',
    'Cessna 206': 'Cessna 206',
    'Cessna 402C': 'Cessna 402',
    'Cessna 501': 'Cessna Citation',
    
    # Bell helicopters
    'Bell 206': 'Bell 206',
    'Bell 212': 'Bell 212',
    'Bell 205': 'Bell 205',
    'Bell Huey': 'Bell UH-1',
    'UH': 'Bell UH-60',
    
    # Embraer
    'Embraer 110': 'Embraer EMB-110',
    'Embraer 120': 'Embraer EMB-120',
    'Embraer ERJ': 'Embraer ERJ-190',
    
    #junker
    'Junkers JU': 'Junkers Ju-52',
    'Junkers F': 'Junkers F-13',
    'Junkers G': 'Junkers G-31',
    'Messerschmitt M': 'Messerschmitt M-20',

    #
    'Catalina Flying Boat': 'Consolidated PBY',
    'Short Sandringham': 'Short Sandringham',
    'Sikorsky S': 'Sikorsky S-43',
    'Consolidated PBY': 'Consolidated PBY',
    
    'DC': 'Douglas DC-3',  
    'PA': 'Piper PA-31',   
    'VC': 'Vickers Viking', 
    }

    # Apply manual corrections
    df['Aircraft'] = df['Aircraft'].replace(aircraft_corrections)

    non_valid_entries = ['??', 'Pepa  -', 'Pindi-Khut  -', 'Taipei -', 'Near ', 'Off ', '?', '-']
    df['Location'] = df['Location'].replace(non_valid_entries, 'Not Specified')

    # cleaning the operators column and replacing the null value:
    df['Operator'] = df['Operator'].fillna('Not Specify')

    # replacing the missing values

    spelling_corrections = {
        'Aeroflot': 'Aeroflot',
        'USSRAeroflot': 'Aeroflot USSR',
        'Airways World American Pan': 'Pan American World Airways',
        'Airways American Pan': 'Pan American Airways',
        'Airways Grace American Pan': 'Pan American Grace Airways',
        'Lufthansa Deutsche': 'Deutsche Lufthansa',
        'Airways Overseas British': 'British Overseas Airways Corporation',
        'Airways European British': 'British European Airways',
        'Airways British': 'British Airways',
        'Force Air U.S. - Military': 'U.S. Air Force',
        'Army U.S. - Military': 'U.S. Army',
        'Navy U.S. - Military': 'U.S. Navy',
        'Force Air Royal - Military': 'Royal Air Force',
        'Service Mail Aerial US': 'U.S. Aerial Mail Service',
        'Lines Air United': 'United Air Lines',
        'Lines Air Eastern': 'Eastern Air Lines',
        'Lines Air Delta': 'Delta Air Lines',
        'Airlines American': 'American Airlines',
        'Airlines Continental': 'Continental Airlines',
        'Airlines Korean': 'Korean Air',
        'Airlines China': 'China Airlines',
        'Force Air Republican Afghan - Military': 'Afghan Republican Air Force',
        'Corporation Aviation National China': 'China National Aviation Corporation',
        'Airways Dutch Royal KLM': 'KLM Royal Dutch Airlines',
        'Airlines Dutch Royal KLM': 'KLM Royal Dutch Airlines',
        'Aerolinie Ceskoslovenske': 'Czechoslovak Airlines',
        'Airlines Hungarian Malev': 'Malev Hungarian Airlines',
        'Airlines Polish Lot': 'LOT Polish Airlines',
        'Force Air Soviet - Military': 'Soviet Air Force',
        'Force Air Russian - Military': 'Russian Air Force',
        'Aviacion de Cubana': 'Cubana de Aviación',
        'Airlines International Pakistan': 'Pakistan International Airlines',
        'Corporation Aviation National': 'China National Aviation Corporation',
        'Swissair': 'Swissair',
        'Alitalia': 'Alitalia',
        'Air France': 'Air France',
        'France Air': 'Air France'
    }
    df['Operator'] = df['Operator'].replace(spelling_corrections)

    # standardizing the operator column
    military_standardizations = {
        'Force Air U.S. Army - Military': 'U.S. Army Air Forces',
        'Forces Air Army U.S. - Military': 'U.S. Army Air Forces',
        'Corps Marine U.S. - Military': 'U.S. Marine Corps',
        'Corps Marine U.S. - VietnamMilitary': 'U.S. Marine Corps',
        'Army U.S. - VietnamMilitary': 'U.S. Army',
        'Force Air U.S. - VietnamMilitary': 'U.S. Air Force',
        'Force Air U.S. - GermanyMilitary': 'U.S. Air Force',
        'Force Air U.S. - PakistanMilitary': 'U.S. Air Force',
        'Force Air U.S. - VirginiaMilitary': 'U.S. Air Force',
        'Force Air U.S. - KoreaMilitary': 'U.S. Air Force',
        'Force Air U.S. - DekotaMilitary': 'U.S. Air Force',
        'Force Air U.S. - JerseyMilitary': 'U.S. Air Force',
        'Force Air U.S. - MexicoMilitary': 'U.S. Air Force',
        'Force Air U.S. - RicoMilitary': 'U.S. Air Force',
        'Navy States United - Military': 'U.S. Navy',
        'Navy US  - Military': 'U.S. Navy',
        'Navy U.S. - KoreaMilitary': 'U.S. Navy',
        'Navy U.S. - VietnamMilitary': 'U.S. Navy',
        'Navy U.S. - IslandsMilitary': 'U.S. Navy',
        'Navy U.S. - JerseyMilitary': 'U.S. Navy',
        'Navy German - Military': 'German Navy',
        'Navy German - SeaMilitary': 'German Navy',
        'Navy British Royal - Military': 'Royal Navy',
        'Force Air Canadian Royal - Military': 'Royal Canadian Air Force',
        'Force Air Royal - LankaMilitary': 'Sri Lankan Air Force',
        'Force Air Lanka Sri - LankaMilitary': 'Sri Lankan Air Force'
    }
    df['Operator'] = df['Operator'].replace(military_standardizations)

    # Adding of some new columns like 
    # 1. FATALITY RATE
    # 2. Decade
    # 3. SEVERITY LEVEL
    # TO ENHANCE MY ANALYSIS

    # Creating the fatality_rate column
    df['Fatality_Rate'] = (df['Fatalities (air)'] / df['Aboard']) * 100

    # Creating the Decade columns
    df['Decade'] = (df['Year'] // 10) * 10

    # Creating the Severity Level columns
    df['Severity_Level'] = df['Fatality_Rate'].apply(lambda x: 
    'Minor' if x == 0 else 
    'Major' if x < 50 else 
    'Catastrophic' if x < 100 else 
    'Total Loss' if x == 100 else 'Not Specified')

    st.title("Air Crashes Analysis")
    st.write(df)
    return df

try:
    df = load_data()

     # Filter Section
    st.sidebar.header("Filter options")
    # country filter

    selected_countries = st.sidebar.multiselect(
        "Select Country",
        options=df["Country"].unique(),
        default=df["Country"].unique()
    )

    # continent filter
    selected_continents = st.sidebar.multiselect(
        "Select Continent",
        options=df["Continent"].unique(),
        default=df["Continent"].unique()
    )

    #Manufacurer Category filter
    selected_category = st.sidebar.multiselect(
        "Select Manufacturer Category",
        options=df["Manufacturer_Category"].unique(),
        default=df["Manufacturer_Category"].unique()
    )

    # Month filter
    month_order= ["January", "Febuary", "March", "April", "May", "June", "July", "August", "September", "October", "December"]
    selected_months = st.sidebar.multiselect(
        "Select Month",
        options=month_order,
        default=month_order
    )

    # Severity Level filter
    Severity_order = ["Low", "Medium", "High"]
    selected_severity = st.sidebar.selectbox(
        "Select Severity Level",
        options= ["All"] + Severity_order,
        index=0
    )

    # Decade filter
    unique_decades = sorted(df['Decade'].unique())
    decades_range = st.sidebar.slider(
        'Select Decade Range',
        min_value=int(unique_decades[0]),
        max_value=int(unique_decades[-1]),
        value=(int(unique_decades[0]), int(unique_decades[-1]))
    )

    # applying filter to dataframe
    filtered_df = df.copy()

    # apply multiselect filter
    filtered_df = filtered_df[filtered_df["Country"].isin(selected_countries)]
    filtered_df = filtered_df[filtered_df["Continent"].isin(selected_continents)]
    filtered_df = filtered_df[filtered_df["Manufacturer_Category"].isin(selected_category)]
    filtered_df = filtered_df[filtered_df["Month Name"].isin(selected_months)]

    # applying filter for selectbox
    if selected_severity != 'All':
        filtered_df = filtered_df[filtered_df['Severity_Level'] == selected_severity]

    # applying filter for slider
    filtered_df = filtered_df[
        (filtered_df['Decade'] >= decades_range[0]) &
        (filtered_df['Decade'] <= decades_range[1])
    ]
    

    #st.subheader('Filtered Data')
    #st.dataframe(filtered_df, use_container_width=True)

    # Section 2
    no_of_crashes = len(filtered_df)
    total_fatalities = filtered_df["Fatalities (air)"].sum()
    avg_fatalities = filtered_df["Fatalities (air)"].mean()
    fatality_rate = (filtered_df["Fatalities (air)"].sum() / filtered_df["Aboard"].sum()) * 100
    top_manufacturer = filtered_df['Aircraft Manufacturer'].value_counts().idxmax()
    # Displaying the KPI
    st.write("### KPI Overview")
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.metric("Total Crashes", no_of_crashes)
    with col2:
        st.metric("Total Fatalities", f"{total_fatalities:,}")
    with col3:
        st.metric("Avg. Fatalities", f"{avg_fatalities:.2f}")
    with col4:
        st.metric("Fatality Rate", f"{fatality_rate:.2f}%")
    with col5:
        st.metric("Top Manufacturer in Crashes", top_manufacturer)
    # Section 3: Analysis Findings based on research question

    st.write("### Analysis Findings And Research Questions")

    #Question 1: What is the trend of total fatalities over the years?
    st.header("1. Yearly Trend By Fatalities")
    ques_1 = df.groupby('Year')['Fatalities (air)'].sum()
    st.write(ques_1)
    ques_1_df = ques_1.reset_index()
    #Creating chart for ques_1
    chart_1 = alt.Chart(ques_1_df).mark_line(point=True, color="red").encode(
        x = alt.X("Year:O", title="Year"),
        y = alt.Y("Fatalities (air):Q", title="Total Fatalities"),
        #color=alt.Color('Year:Q', scale=alt.Scale(scheme='reds')),
        tooltip=["Year", "Fatalities (air)"]
    ).properties(
        title= "Yearly Trend of Air Fatalities"
    )
    st.altair_chart(chart_1, use_container_width=True)


    # Question2:Which aircraft manufacturers are associated with the highest number of fatalities?
    st.header("2. Aircraft Manufacturer By Fatalities")
    ques_2 = df.groupby('Aircraft Manufacturer')['Fatalities (air)'].sum().sort_values(ascending=False).head(10)
    st.write(ques_2)
    ques_2_df = ques_2.reset_index()
    #Creating chart for ques_2
    chart_2 = alt.Chart(ques_2_df).mark_bar().encode(
        x = alt.X("Aircraft Manufacturer:N",
            sort=alt.EncodingSortField(field="Fatalities (air)", op="sum", order='descending'),
            axis=alt.Axis(title='Aircraft Manufacturer')),
        y = alt.Y("Fatalities (air):Q", title="Total_fatalities"),
        color=alt.Color("Fatalities (air):Q", scale=alt.Scale(scheme="turbo")),
        tooltip=["Aircraft Manufacturer", "Fatalities (air)"]
    ).properties(
        title="Top 10 Aircraft Manufacturer By Fatalities"
    )
    st.altair_chart(chart_2, use_container_width=True)


    # Question3:  Has the accident trend for each manufacturer category changed over the decades?
    st.header("3. Manufacturer Category By Decade")
    ques_3 = df.groupby(['Decade','Manufacturer_Category']).size().unstack(fill_value=0)
    st.write(ques_3)
    long_df = ques_3.reset_index().melt(id_vars='Decade', var_name='Manufacturer_Category', value_name='Count')
    #Creating chart for ques_3
    chart_3 = alt.Chart(long_df).mark_bar().encode(
        x=alt.X('Decade:O', title='Decade'),
        y=alt.Y('Manufacturer_Category:N', title='Manufacturer Category'),
        color=alt.Color('Count:Q', title='Number of Incidents',
                scale=alt.Scale(scheme='viridis')),
        tooltip=['Decade', 'Manufacturer_Category', 'Count']
    ).properties(
        title='Incidents Heatmap by Decade and Manufacturer Category'
    )
    st.altair_chart(chart_3, use_container_width=True)



    # Question4: How do accident rates compare between continents over the decades?
    st.header("4. Accident Rate Of Continent Over Decade")
    ques_4 = df.groupby(['Decade','Continent']).size().unstack(fill_value=0)
    st.write(ques_4)
    long_df = ques_4.reset_index().melt(id_vars='Decade', var_name='Continent', value_name='Count')
    # Creating Chart for ques_4
    chart_4 = alt.Chart(long_df).mark_bar().encode(
        x=alt.X('Decade:O', title='Decade'),
        y=alt.Y('Count:Q', title='Number of Incidents'),
        color=alt.Color('Continent:N', title='Continent'),
        tooltip=['Decade', 'Continent', 'Count']
    ).properties(
        title='Incidents by Decade and Continent'
    )

    st.altair_chart(chart_4, use_container_width=True)



    # Question5: What is the proportion of ground fatalities vs. air fatalities over time?
    st.header("5. Yearly Proportion of ground Fatalities and Air Fatalities")
    ques_5 = df.groupby('Year')[['Fatalities (air)','Ground']].sum()
    st.write(ques_5)
    long_df = ques_5.reset_index().melt(id_vars='Year', var_name='Metric', value_name='Count')
    # creating chart for ques_5
    chart_5 = alt.Chart(long_df).mark_line().encode(
        x=alt.X('Year:O', title='Year'),
        y=alt.Y('Count:Q', title='Number of Fatalities'),
        color=alt.Color('Metric:N', title='Metric'),
        tooltip=['Year', 'Metric', 'Count']
    ).properties(
        title='Fatalities (Air) vs. Ground Fatalities Over Time'
    )
    st.altair_chart(chart_5, use_container_width=True)


    # Question 6: How does the distribution of severity_level vary across different continents?    
    st.header("6. Severity Level Distribution Across Continent")
    ques_6 = pd.crosstab(df['Continent'], df['Severity_Level'])
    st.write(ques_6)
    long_df = ques_6.reset_index().melt(id_vars='Continent', var_name='Severity_Level', value_name='Count')

    # Visualizing ques_6
    chart_6 = alt.Chart(long_df).mark_bar().encode(
        x=alt.X('Continent:N', title='Continent'),
        y=alt.Y('Count:Q', title='Number of Incidents'),
        color=alt.Color('Severity_Level:N', title='Severity Level'),
        tooltip=['Continent', 'Severity_Level', 'Count']
    ).properties(
        title='Incidents by Continent and Severity Level'
    )
    st.altair_chart(chart_6, use_container_width=True)


    # Question7: Which quarter of the year records the highest number of accidents?
    st.header("7. Highest Number of Accident by Quarter")
    ques_7 = df.groupby('Quarter').size().reset_index(name='Count').sort_values('Count', ascending=False)
    st.write(ques_7)
    ques_7_df = ques_7.reset_index()
    # Creating chart for ques_7
    chart_7 = alt.Chart(ques_7_df).mark_bar().encode(
        x=alt.X('Quarter:N',
            sort=alt.EncodingSortField(field="Count", op="sum", order='descending')),
        y=alt.Y('Count:Q', title='Number of Incidents'),
        tooltip=['Quarter', 'Count']
    ).properties(
        title='Incident Counts by Quarter'
    )
    st.altair_chart(chart_7, use_container_width=True)

    # Question8: How do aboard passengers vs. fatalities compare in each year?
    st.header("8. Yearly Trend of Aboard passanger vs Fatalities")
    ques_8 = df.groupby('Year')[['Aboard','Fatalities (air)']].sum()
    st.write(ques_8)
    long_df = ques_8.reset_index().melt(id_vars='Year', var_name='Metric', value_name='Count')
    chart_8 = alt.Chart(long_df).mark_line().encode(
        x=alt.X('Year:O', title='Year'),
        y=alt.Y('Count:Q', title='Number of People'),
        color=alt.Color('Metric:N', title='Metric'),
        tooltip=['Year', 'Metric', 'Count']
    ).properties(
        title='Comparison of People Aboard vs. Fatalities Over Time'
    )
    st.altair_chart(chart_8, use_container_width=True)


    # Question8: How do aboard passengers vs. fatalities compare in each year?
    st.header("9. Monthly Deadliest Accident")
    ques_9 = df.groupby('Month Name')['Fatalities (air)'].max().sort_values(ascending=False).head(10)
    st.write(ques_9)
    ques_9_df = ques_9.reset_index(name="Fatalities")
    # Creating chart for ques_9
    chart_9 = alt.Chart(ques_9_df).mark_bar().encode(
        x=alt.X('Month Name:N',
            sort=alt.EncodingSortField(field="Fatalities", op="sum", order='descending')),
        y=alt.Y('Fatalities:Q', title='Maximum Fatalities'),
        tooltip=['Month Name', 'Fatalities']
    ).properties(
        title='Top 10 Months by Maximum Fatalities'
    )
    st.altair_chart(chart_9, use_container_width=True)

    # Question10: How do accident counts vary by day of the week
    st.header("10. Crashes Daily Trend")
    ques_10 = df.groupby("Day").size().reset_index(name='Count')
    st.write(ques_10)
    ques_10_df = ques_10.reset_index()

    #creating chart for ques_10
    chart_10 = alt.Chart(ques_10_df).mark_bar().encode(
        x=alt.X('Day:N', sort='-y'),
        y=alt.Y('Count:Q', title='Number of Incidents'),
        tooltip=['Day', 'Count']
    ).properties(
        title='Incidents by Day of the Week'
    )
    st.altair_chart(chart_10, use_container_width=True)

except FileNotFoundError:
    st.error("The file was not found. Please check the file path.")
except pd.errors.EmptyDataError:
    st.error("The file is empty. Please check the file contents.")
except Exception as e:
    st.error(f"An error occurred: {e}")