# Requirements


<!-- @import "[TOC]" {cmd="toc" depthFrom=1 depthTo=6 orderedList=false} -->

<!-- code_chunk_output -->

- [Requirements](#requirements)
  - [Problem Description](#problem-description)
  - [Target User Of Application](#target-user-of-application)
  - [Functional Requirements](#functional-requirements)
    - [1. Home page](#1-home-page)
    - [2. Login page](#2-login-page)
    - [3. Signup Page](#3-signup-page)
    - [4. Search Page](#4-search-page)
    - [5. Result Page](#5-result-page)
    - [6. House Detail Page](#6-house-detail-page)
    - [7. Wishlist Page](#7-wishlist-page)
  - [Non-functional Requirements](#non-functional-requirements)
  - [Data Dictionary](#data-dictionary)
  - [Use Case Model](#use-case-model)
  - [UI Mockups](#ui-mockups)
    - [Homepage](#uhomepageu)
    - [Browse Page](#ubrowse-pageu)
      - [Filter by Type](#filter-by-type)
      - [Filter by Price](#filter-by-price)
      - [Filter by Area](#filter-by-area)
    - [Search Result](#usearch-resultu)
        - [Result By Type/Area](#result-by-typearea)
        - [Result By Price](#result-by-price)
    - [Selection](#uselectionu)
        - [Selection by Type/Area](#selection-by-typearea)
        - [Selection by Price](#selection-by-price)

<!-- /code_chunk_output -->


## Problem Description
Housing is essential for everyone, especially in Singapore, a popular destination for foreigners working or studying. Foreign students require rental accommodation, while workers may choose to rent or, in some cases, purchase a resale house if their families relocate with them. Additionally, locals, including young couples not eligible for buying BTO houses, also seek resale options.
Our team is in the process of developing a platform to help people find suitable housing. The platform will not only provide options based on budget, property type and location, but will also offer information on nearby schools, hospitals, supermarkets, shopping malls, and transportation distances to cater to the diverse requirements of individuals.


## Target User Of Application
The application is designed for residents in Singapore who are looking to either rent or purchase a house.
The target users include:
• Local married couples, families
• Foreign students studying in Singapore.
• Foreign workers employed in Singapore.


## Functional Requirements

### 1. Home page
• User can access the login page from the home page.
• User can register for a new account from the home page.

### 2. Login page
• User can log in his/her account.
• If the user forgets his/her account password, he/she can recover it.

### 3. Signup Page
• User can register for a new account.

### 4. Search Page
• User can select between “For rent” and “For sale”.
• User has the option to search for properties by type, such as condo or HDB.
• User is allowed to choose the types of flats.
• User can specify the area of the property.
• User can indicate whether he/she want the property to be near schools, hospitals, supermarkets, MRTstations, or bus stops.
• User can search for his/her desired house by inputting their estimated price.

### 5. Result Page
• User shall be able to view all houses for rent that meet his/her requirements.
• User shall be able to view all houses for sale that meet his/her requirements.

### 6. House Detail Page
• For rent: user can check the details of the house, such as amenities and facilities, floor size and the distance from MRT station/bus stop.
• For purchases: user can check the details of the house, such as amenities, facilities, distance from MRT station/bus stop, floor size, furnishing condition and tenure.

### 7. Wishlist Page
• User can save the houses of interest.


## Non-functional Requirements
1) The system’s downtime should not exceed 5 hours annually
2) The system should present prices in Singapore Dollars (SGD) with precision up to 2 decimal places
3) The system should display FAQ information in the local language corresponding to the specific house
4) The system is required to display the desired search results in 15-20 seconds
5) User should not take more than 10 minutes to create an new account

<!-- pagebreak -->

## Data Dictionary

|              |                   |
| ------------ | ----------------- |
| Created by   | Teng Fanru        |
| Date Created | 6th February 2024 |
| User Account |                   |
| Database     |                   |

<!-- pagebreak -->

## Use Case Model

To be Added

<!-- pagebreak -->

## UI Mockups

### <u>Homepage</u>
![homePage](/Workspace/Documentation/Lab1/mockups/Homepage.png)

### <u>Browse Page</u>
![SearchPage](/Workspace/Documentation/Lab1/mockups/SearchPage.png)

#### Filter by Type
![SearchByType](/Workspace/Documentation/Lab1/mockups/FilterByType.png)

#### Filter by Price
![SearchByPrice](/Workspace/Documentation/Lab1/mockups/PricePage.png)

#### Filter by Area
![SearchByArea](/Workspace/Documentation/Lab1/mockups/FilterByArea.png)

### <u>Search Result</u>

##### Result By Type/Area
![SearchTypeResult](/Workspace/Documentation/Lab1/mockups/ResultsByTypePage.png)

##### Result By Price
![SearchPriceResult](/Workspace/Documentation/Lab1/mockups/ResultsByPricePage.png)

### <u>Selection</u>

##### Selection by Type/Area
![SearchTypeOrAreaSelection](/Workspace/Documentation/Lab1/mockups/HouseDetailsByTypePage.png)

##### Selection by Price
![SearchPriceSelection](/Workspace/Documentation/Lab1/mockups/HouseDetailsByPricePage.png)


