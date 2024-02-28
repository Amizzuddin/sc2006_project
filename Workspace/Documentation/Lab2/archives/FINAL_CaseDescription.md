-------
# <div style="text-align: right">Software Requirements Specification <br/> for <br/> Property Predictive Application</div> {ignore=true}
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>
<br/>

<div style="text-align: right">Version 1.0 approved</div>

<div style="text-align: right">Prepared by Fanru</div>

<div style="text-align: right">Team 5</div>

<div style="text-align: right">4th Feb 2024</div>

<!-- pagebreak -->

# Table Of Contents
<!-- @import "[TOC]" {cmd="toc" depthFrom=1 depthTo=6 orderedList=false} -->

<!-- code_chunk_output -->

- [Table Of Contents](#table-of-contents)
  - [Problem Description](#problem-description)
  - [Target User Of Application](#target-user-of-application)
  - [Functional Requirements](#functional-requirements)
    - [1. Home page](#1-home-page)
    - [2. Search Page](#2-search-page)
    - [3. Result Page](#3-result-page)
    - [4. House Detail Page](#4-house-detail-page)
  - [Non-functional Requirements](#non-functional-requirements)
    - [Usability](#usability)
    - [Reliability](#reliability)
    - [Performance](#performance)
    - [Supportability](#supportability)
  - [Data Dictionary](#data-dictionary)
  - [Use Case Model](#use-case-model)
  - [Use Case Description](#use-case-description)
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

| Name | Date | Reason For Change | Version |
| ---- | ---- | ----------------- | ------- |
|      |      |                   |         |

<!-- pagebreak -->

## Problem Description
Housing is essential for everyone, especially in Singapore, a popular destination for foreigners working require accommodation, while workers may choose to purchase a resale house if their families relocate with them. Additionally, locals, including young couples not eligible for buying BTO houses, also seek resale options.
Our team is in the process of developing a platform to help people find suitable housing. The platform will not only provide options based on budget, property type and location, but will also offer information on the estimate appreciation property value if they decide to use property as investment.
<br/>

## Target User Of Application
The application is designed for residents in Singapore who are looking to either rent or purchase a house.
The target users include:
• Local married couples, families
• Housing Agent
• Foreign workers employed in Singapore
• Inividuals invest in properties
<br/>

<!-- pagebreak -->

## Functional Requirements

### 1. Home page
• User will be taken here which displays notes and purpose of the webpage

### 2. Search Page
• User can search properties based on "Price", "Area" and "Type"

### 3. Result Page
• User shall be able to view all houses for sale that meet his/her requirements.

### 4. House Detail Page
• User can view the estimated apprciation value

## Non-functional Requirements

### Usability
• The system downtime should not exceed 5 hours annually
• System should be user friendly
• The system should present prices in Singapore Dollars (SGD) with precision up to 2 decimal places
• The system should display FAQ information
### Reliability
System should not stop working despite invalid input from use
### Performance
The system is required to display the desired search results in 15-20 seconds
### Supportability
System should run on web based to be able to run on any device

<!-- pagebreak -->

## Data Dictionary

|                                   |                                                                                                                                              |
| --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| Created by                        | Teng Fanru                                                                                                                                   |
| Date Created                      | 6th February 2024                                                                                                                            |
| User Account                      | Users can access their accounts by inputting their password                                                                                  |
| Database                          | A spreadsheet that includes users’ account information, such as usernames, registered email addresses, passwords and wishlist items          |
| Wishlist                          | A list where users can add properties to save them for future reference                                                                      |
| Application Programming Interface | An API acts as a bridge between the frontend and backend, enabling communication and data exchange                                           |
| Property Price                    | A column under the ‘For rent” item displays the rental price, while another column under the ‘For sale” item shows the price of the property |
| Location of Amenities             | The distances between the property and nearby schools/hospitals/supermarkets/MRT stations/bus stations                                       |
| Amenities Catergories             | schools/hospitals/supermarkets/MRT stations/bus stations                                                                                     |
| Floor size                        | A column that lists out all properties’ floor size                                                                                           |
| Types of flat                     | A column that lists the types of flats, such as 2-room, 3-room, and 5-room, etc                                                              |
| Furnishing conditions             | A column that lists out whether the property is fully furnished or partially furnished                                                       |
| Types of tenure                   | A column that lists the types of property tenure, such as freehold, leasehold, and landed property, etc                                      |


<!-- pagebreak -->

## Use Case Model

![UseCaseModel](/Workspace/Documentation/Lab1/UseCaseDiagram.png)

<!-- pagebreak -->

## Use Case Description

|                |              |                    |              |
| -------------- | ------------ | ------------------ | ------------ |
| Use Case ID:   | 0.0          |                    |              |
| Use Case Name: |              |                    |              |
| Created By:    | Amizzuddin   | Last Updated By:   | Amizzuddin   |
| Date Created:  | 8th Feb 2024 | Date Last Updated: | 8th Feb 2024 |

|                       |                                                                                                                                          |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Actor:                | Home buyers, Housing agent and Other inidiviual or enterprise wishes to purchase property                                                |
| Description:          | Finds out if property appreciation value in 5 years and probably comparing with similar type of property of other areas                  |
| Precondition:         | access to webpage                                                                                                                        |
| Postconditions:       |                                                                                                                                          |
| Priority:             | High                                                                                                                                     |
| Frequency of Use:     | Depends on user                                                                                                                          |
| Flow Of Events:       | 1. Search the property (By area,price or type)<br/> 2. Select the listed properties <br/>3. Display estimate property appreciation value |
| Alternative Flows:    | None                                                                                                                                     |
| Exceptions:           | Application will display "Unable to make prediction based on selection due to some reason"                                               |
| Includes:             | Every request, application will retrieve data from database                                                                              |
| Special Requirements: | Unit test and Application integration test                                                                                               |
| Assumptions:          | User only interest in how much profit they can estimate to make if they wish to sell property at certain time                            |
| Notes and Issues:     | To be Determine                                                                                                                          |


<!-- pagebreak -->

## UI Mockups

### <u>Homepage</u>
![HomePage](/Workspace/Documentation/Lab1/mockups/HomePage.png)

### <u>Browse Page</u>
![SearchPage](/Workspace/Documentation/Lab1/mockups/SearchPage.png)

#### Filter by Type
![SearchByType](/Workspace/Documentation/Lab1/mockups/FilterByType.png)

#### Filter by Price
![SearchByPrice](/Workspace/Documentation/Lab1/mockups/PricePage.png)

#### Filter by Area
![SearchByArea](/Workspace/Documentation/Lab1/mockups/FilterByArea.png)

### <u>Search Result</u>

#### Result By Type/Area
![SearchTypeResult](/Workspace/Documentation/Lab1/mockups/ResultsByTypePage.png)

#### Result By Price
![SearchPriceResult](/Workspace/Documentation/Lab1/mockups/ResultsByPricePage.png)

### <u>Selection</u>

#### Selection by Type/Area
![SearchTypeOrAreaSelection](/Workspace/Documentation/Lab1/mockups/HouseDetailsByTypePage.png)

#### Selection by Price
![SearchPriceSelection](/Workspace/Documentation/Lab1/mockups/HouseDetailsByPricePage.png)


