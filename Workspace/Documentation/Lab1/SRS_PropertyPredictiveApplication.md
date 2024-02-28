---
presentation:
  theme: white.css
  slideNumber: false # Display the page number of the current slide
puppeteer:
  displayHeaderFooter: true
  path: ""
  # headerTemplate: "<span STYLE='font-size:100'>This is header</span>"
  # footerTemplate: "<span>This is footer</span>"
---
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

<div style="text-align: right">Prepared by Fanru, Amizzuddin</div>

<div style="text-align: right">Team 5</div>

<div style="text-align: right">4th Feb 2024</div>

<!-- pagebreak -->

# Table Of Contents
<!-- @import "[TOC]" {cmd="toc" depthFrom=1 depthTo=6 orderedList=false} -->

<!-- code_chunk_output -->

- [Table Of Contents](#table-of-contents)
- [1. Introduction](#1-introduction)
  - [1.1 Purpose](#11-purpose)
  - [1.2 Document Conventions](#12-document-conventions)
  - [1.3 Intended Audience and Reading Suggestions](#13-intended-audience-and-reading-suggestions)
  - [1.4 Product Scope](#14-product-scope)
- [2. Overall Description](#2-overall-description)
  - [2.1 Product Perspective](#21-product-perspective)
  - [2.2 Product Functions](#22-product-functions)
  - [2.3 User Classes and Characteristics](#23-user-classes-and-characteristics)
  - [2.4 Operating Environment](#24-operating-environment)
  - [2.5 Design and Implementation Constraints](#25-design-and-implementation-constraints)
  - [2.6 User Documentation](#26-user-documentation)
  - [2.7 Assumptions and Dependencies](#27-assumptions-and-dependencies)
    - [2.1 Home page](#21-home-page)
    - [2. Enquire Page](#2-enquire-page)
    - [3. Result Page](#3-result-page)
  - [Non-functional Requirements](#non-functional-requirements)
    - [Usability](#usability)
    - [Reliability](#reliability)
    - [Performance](#performance)
    - [Supportability](#supportability)
  - [Use Case Model](#use-case-model)
  - [Use Case Description](#use-case-description)
  - [UI Mockups](#ui-mockups)
    - [Homepage](#uhomepageu)
    - [Enquire Page](#uenquire-pageu)
- [Appendix A: Data Dictionary](#appendix-a-data-dictionary)

<!-- /code_chunk_output -->

| Name       | Date               | Reason For Change    | Version |
| ---------- | ------------------ | -------------------- | ------- |
| Amizzuddin | 28th February 2024 | Add missing sections | 1.1.0   |

<!-- pagebreak -->

# 1. Introduction

## 1.1 Purpose
Housing is essential for everyone, especially in Singapore, a popular destination for foreigners working require accommodation, while workers may choose to purchase a HDB resale house if their families relocate with them. Additionally, locals including young couples that are either not eligible to purchase BTO flat or unwilling for the long wait time for BTO flats to be built, may seek for HDB resale options.

Our team is in the process of developing a platform to assist home buyers to plan their finance on purchasing HDB resale flat. The platform will not only provide estimated HDB resale value based on location, HDB type, remaining lease years and lease commence year; but will also offer information such as location map as well as the weather forecast assuming potential buyer wish to experience the ambience and the neighbour vibes in the selected area.

At the same time, our team feels that this product should be open to public and fuss-free. In other words, there is no need for any login required. Thus, user's personal information is not vulnerable to data breach since there is no user's data stored.

## 1.2 Document Conventions
**Software Requirements Specification Format**: This document follows IEEE standard. Priorities of higher level requirements are inherited by detailed level requirements
**Font**: Arial
**Main Header**: Size 40, Bold 
**Subsection Header**: Size 25, Bold
**Content**: Size 15
Further conventions on the terms used could be found at [Appendix A – Data Dictionary Section](#appendix-a-data-dictionary)

## 1.3 Intended Audience and Reading Suggestions
This document is intended for users (potential home buyers), product software developers, testers and possibily potential business partners (such as real estate agents and home investors)

This documents provide a detail information of the different components of the application, its intended use and justification for such feature exists.

## 1.4 Product Scope
The application will be web based application which include a UI interface that easy to navigate. The application backend will be responsible to fetch the latest information periodically to ensure the "close to perfect" estimation of HDB resale flat price.

<!-- pagebreak -->

# 2. Overall Description

## 2.1 Product Perspective


## 2.2 Product Functions

## 2.3 User Classes and Characteristics

## 2.4 Operating Environment

## 2.5 Design and Implementation Constraints

## 2.6 User Documentation

## 2.7 Assumptions and Dependencies


### 2.1 Home page
User will be view displays notes and purpose of the webpage

### 2. Enquire Page
User can select properties based on "Type", "Location" and "Remaining year of lease"

### 3. Result Page
User shall be able to view:
  - The selected his/her requirements
  - Predicted resale house value based on the requirements
  - Map of the selected "Location"
  - The current Singapore weather condition assuming user decide to view the environment of location and property

## Non-functional Requirements

### Usability
- The system downtime should not exceed 5 hours annually
- System should be user friendly
- The system should present prices in Singapore Dollars (SGD) with precision up to 2 decimal places
- The syst
### Reliability
System should not stop working despite invalid input from use
### Performance
The system is required to display the desired search results in 15-20 seconds
### Supportability
System should run on web based to be able to run on any device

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

|                       |                                                                                                                                                            |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Actor:                | Home buyers, Housing agent and Other indivisual or enterprise wishes to purchase property                                                                  |
| Description:          | Finds out if property appreciation value in 5 years and probably comparing with similar type of property of other areas                                    |
| Precondition:         | access to webpage                                                                                                                                          |
| Postconditions:       |                                                                                                                                                            |
| Priority:             | High                                                                                                                                                       |
| Frequency of Use:     | Depends on user                                                                                                                                            |
| Flow Of Events:       | 1. Search the property (By area,type or remaining year of lease)<br/> 2. Select the listed properties <br/>3. Display estimate property appreciation value |
| Alternative Flows:    | None                                                                                                                                                       |
| Exceptions:           | Application will display "Unable to make prediction based on selection due to some reason"                                                                 |
| Includes:             | Every request, application will retrieve data from database                                                                                                |
| Special Requirements: | Unit test and Application integration test                                                                                                                 |
| Assumptions:          | User only interest in how much profit they can estimate to make if they wish to sell property at certain time                                              |
| Notes and Issues:     | To be Determine                                                                                                                                            |


<!-- pagebreak -->

## UI Mockups

### <u>Homepage</u>
![HomePage](/Workspace/Documentation/Lab1/mockups/HomePage.png)

### <u>Enquire Page</u>
![SearchPage](/Workspace/Documentation/Lab1/mockups/EnquirePage.png)


# Appendix A: Data Dictionary
| Term                 | Description                                                                                                       |
| -------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Frontend             | Refers to interface layer between user and our software application                                               |
| Backend              | Application services which does not interact with user but responsible data manipulation                          |
| Services             | Parts of backend that perform particular task (example: model training, retrieve data from external source, etc.) |
| API                  | Serve as intermediary between Backend and external data source (such as www.data.gov.sg)                          |
| Real-time API        | Real-time exchange data between backend and external source                                                       |
| User                 | Refers to anyone that uses application                                                                            |
| Database             | A spreadsheet that includes the predicted price of the property                                                   |
| Property Price       | Predicted price of the property based on requirement ("Location", "Price" and "Year of Lease")                    |
| Location of property | Location of the property (example: AngMoKio, Bishan, Bedok, etc.)                                                 |
| Type of property     | HDB Types (example: 2-room, 3-room, and 5-room, etc)                                                              |
| Year of lease        | Remaining year of the lease.                                                                                     |