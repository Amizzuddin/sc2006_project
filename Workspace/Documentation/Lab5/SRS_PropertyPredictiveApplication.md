<!-- ---
presentation:
  theme: white.css
  slideNumber: false # Display the page number of the current slide
puppeteer:
  displayHeaderFooter: true
  path: "" -->
  <!-- # headerTemplate: "<span STYLE='font-size:100'>This is header</span>"
  # footerTemplate: "<span>This is footer</span>" -->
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

<div style="text-align: right">Version 1.2 approved</div>

<div style="text-align: right">Prepared by Fanru, Amizzuddin</div>

<div style="text-align: right">Team 5</div>

<div style="text-align: right">14th Apr 2024</div>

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
    - [2.4.1 Production](#241-production)
    - [2.4.2 Development](#242-development)
  - [2.5 Design and Implementation Constraints](#25-design-and-implementation-constraints)
  - [2.6 User Documentation](#26-user-documentation)
  - [2.7 Assumptions and Dependencies](#27-assumptions-and-dependencies)
- [3. External Interface Requirements](#3-external-interface-requirements)
  - [3.1 User Interfaces](#31-user-interfaces)
    - [3.1.1-Home Page](#u311-home-pageu)
    - [3.1.2-Browse Page](#u312-browse-pageu)
    - [3.1.2-Results Page](#u312-results-pageu)
  - [3.2 Hardware Interfaces](#32-hardware-interfaces)
  - [3.3 Software Interfaces](#33-software-interfaces)
  - [3.4 Communication Interfaces](#34-communication-interfaces)
- [4. System Features](#4-system-features)
  - [4.1 Home](#41-home)
    - [4.1.1 Description](#411-description)
    - [4.1.2 Use Case](#412-use-case)
    - [4.1.3 Functional Requirements](#413-functional-requirements)
  - [4.2 Enquire](#42-enquire)
    - [4.2.1 Description](#421-description)
    - [4.2.2 Use Case](#422-use-case)
    - [4.2.3 Functional Requirements](#423-functional-requirements)
- [5. Non-functional Requirements](#5-non-functional-requirements)
  - [5.1 Usability](#51-usability)
  - [5.2 Reliability](#52-reliability)
  - [5.3 Performance](#53-performance)
  - [5.4 Supportability](#54-supportability)
  - [5.5 Security](#55-security)
- [Appendix A: Data Dictionary](#appendix-a-data-dictionary)
- [Appendix B: Analysis Models](#appendix-b-analysis-models)
  - [Use Case diagram](#use-case-diagram)
  - [Dialog Map (State Machine Diagram)](#dialog-map-state-machine-diagram)
  - [UML Class Diagram](#uml-class-diagram)
  - [Key boundary Classes and Control Classes](#key-boundary-classes-and-control-classes)
  - [Sequence Diagram: Predict Resale Price](#sequence-diagram-predict-resale-price)
  - [Sequence Diagram: Display Weather Forecast](#sequence-diagram-display-weather-forecast)
  - [System Architecture](#system-architecture)

<!-- /code_chunk_output -->

| Name       | Date               | Reason For Change    | Version |
| ---------- | ------------------ | -------------------- | ------- |
| Amizzuddin | 28th February 2024 | Add missing sections | 1.0   |
| Fanru | 27th March 2024 | Update use case description | 1.1   |
| Fanru | 14th April 2024 | Refine document and update analysis models  | 1.2   |

<!-- pagebreak -->

# 1. Introduction

## 1.1 Purpose
Housing is essential for everyone, especially in Singapore, a popular destination for foreigners working require accommodation, while workers may choose to purchase a HDB resale house if their families relocate with them. Additionally, locals including young couples that are either not eligible to purchase BTO flat or unwilling for the long wait time for BTO flats to be built, may seek for HDB resale options.

Our team is in the process of developing a platform to assist home buyers to plan their finance on purchasing HDB resale flat. The platform will not only provide estimated HDB resale value based on location, HDB type, storey range, floor area and remaining lease years; but will also offer information such as weather forecast assuming potential buyer wish to know the weather in the selected area before viewing the house.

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
PropertyPredictiveApplication is a must one-stop application for any one who have interest in the property market. It is simple to use and more importantly fuss-free. User who are new to the property market can use this application as a steping stone to learn the market. In addition, in order to avoid user from getting into bad weather which can ruin the experience. The application provides realtime weather forecast.

## 2.2 Product Functions
PropertyPredictiveApplication has only one functions:
- Estimates HDB reslae price based on User inputs
- Displays the weather forecast

## 2.3 User Classes and Characteristics
Nil

## 2.4 Operating Environment
Section lists the operating environment for both production and developments of PropertyPredictiveApplication

### 2.4.1 Production
Application is containerized (docker) and deployed in any cloud services.

### 2.4.2 Development
The base development environment is based on devcontainer. This is to ensure all developers are having the same environment and tools.
| Development                                  | Description                                                           |
| -------------------------------------------- | --------------------------------------------------------------------- |
| Front-end: Bootstrap and Flask               | python modules that supports CSS framework                            |
| Back-end: Trio, Requests, SKLearn and Pandas | 1. Dataframe is handled by Pandas                                     |
|                                              | 2. HTTP request handles by Requests                                   |
|                                              | 3. Machine learning models and statistical analysis handle by SKlearn |
|                                              | 4. Overall application process is handled by Trio |

## 2.5 Design and Implementation Constraints
1. This application requires cloud like service to work for web hosting.
2. for ease of integration and development, application is containerized

## 2.6 User Documentation
No documentation required due to simplistic web UI.

## 2.7 Assumptions and Dependencies
1. Application depends on external APIS to obtain informations:
  a. [HDB Resale dataset (2015-2016)](https://beta.data.gov.sg/datasets/d_ea9ed51da2787afaf8e51f827c304208/view)
  b. [HDB Resale dataset (2017-onwards)](https://beta.data.gov.sg/datasets/d_8b84c4ee58e3cfc0ece0d773c8ca6abc/view)
  c. [Weather Forecast](https://beta.data.gov.sg/datasets/d_50d2bbe678607d78d74a0fe6e8b5b6dd/view)
2. It is assumed all datas obtained are update to date and accurate
3. Application assumes user have internet connection

<!-- pagebreak -->

# 3. External Interface Requirements

## 3.1 User Interfaces

The user interface of PredictivePropertyApplication is simple and user-friendly. At the same time, the layouts of the web UI is kept simple to allow for future extensions.

### <u>3.1.1-Home Page</u>
![HomePage](/Workspace/Documentation/Lab5/images/HomePage.png)

<!-- pagebreak -->

### <u>3.1.2-Browse Page</u>
![SearchPage](/Workspace/Documentation/Lab5/images/BrowsePage.png)

<!-- pagebreak -->

### <u>3.1.2-Results Page</u>
![SearchPage](/Workspace/Documentation/Lab5/images/ResultsPage.png)

<!-- pagebreak -->

## 3.2 Hardware Interfaces

The PredictivePropertyApplicatrion supports all devices that:
- Supports web browser
- Must have internet connectivity capability to connect to server web UI

## 3.3 Software Interfaces

PropertyPredictiveApplication supports any devices as long the device support web browser.

The application architecture is based on Python modules as follows:
- Front-end
  - Flask: Web application framework
  - Bootstrap: CSS Framework
- Back-end
  - Requests: HTTP based requests
  - Pandas: Data analysis and manipulation module
  - sklearn: Machine learning models and statistical modelling
  - trio: Writing asynchoronous application

## 3.4 Communication Interfaces

The communication between front-end and back-end is done via function calls. This is possible due to the design of the application which is based on asynchoronous implementation.

<!-- pagebreak -->

# 4. System Features

## 4.1 Home

### 4.1.1 Description
First time user can read about the services provided by PropertyPredictiveApplication.

### 4.1.2 Use Case
|                |              |                    |              |
| -------------- | ------------ | ------------------ | ------------ |
| Use Case ID:   | H1           |                    |              |
| Use Case Name: | Home Page    |                    |              |
| Created By:    | Amizzuddin   | Last Updated By:   | Amizzuddin   |
| Date Created:  | 8th Feb 2024 | Date Last Updated: | 8th Feb 2024 |

|                       |                                                      |
| --------------------- | ---------------------------------------------------- |
| Actor:                | All Users                                            |
| Description:          | Users can read about PredictivePredictiveApplication |
| Precondition:         | Nil                                                  |
| Postconditions:       | Nil                                                  |
| Priority:             | High                                                 |
| Frequency of Use:     | Medium                                               |
| Flow Of Events:       | Nil                                                  |
| Alternative Flows:    | Nil                                                  |
| Exceptions:           | Nil                                                  |
| Includes:             | Nil                                                  |
| Special Requirements: | Nil                                                  |
| Assumptions:          | User is connected to the internet                    |
| Notes and Issues:     | Nil                                                  |

### 4.1.3 Functional Requirements

Nil

<!-- pagebreak -->

## 4.2 Enquire

### 4.2.1 Description
User must select the parameters in order to make HDB resale price prediction along with location map as well as the weather forecast.

### 4.2.2 Use Case

|                |              |                    |               |
| -------------- | ------------ | ------------------ | ------------- |
| Use Case ID:   | E2           |                    |               |
| Use Case Name: | Enquire Page |                    |               |
| Created By:    | Amizzuddin   | Last Updated By:   | Fanru    |
| Date Created:  | 8th Feb 2024 | Date Last Updated: | 27th Mar 2024 |

|                       |                                                                                                        |
| --------------------- | ------------------------------------------------------------------------------------------------------ |
| Actor:                | Users                                                                                                  |
| Description:          | Make HDB resale price prediction                                                                       |
| Precondition:         | User fulfill 5 inputs parameters                                                                       |
| Postconditions:       | System displays the predicted HDB resale flat and weather forecast           |
| Priority:             | High                                                                                                   |
| Frequency of Use:     | High                                                                                                   |
| Flow Of Events:       | 1. User selects 5 inputs `location`, `type`, `floor area`, `remaining lease` and `storey range` |
|                       | 2. System execute prediction process based on latest model (dataset retrieval is done periodically)    |
|                       | 3. System retrieve from API for  weather forecast                            |
|                       | 4. System displays the price prediction and weather forecast                             |
| Alternative Flows:    | E2-AF-S2 If incomplete input                                                                           |
|                       | 1. System Display "Incomplete input"                                                                   |
|                       | 2. System returns to Step 1                                                                            |
| Exceptions:           | Nil                                                                                                    |
| Includes:             | Nil                                                                                                    |
| Special Requirements: | Nil                                                                                                    |
| Assumptions:          | User is connected to internet                                                                          |
| Notes and Issues:     | Nil                                                                                                    |

### 4.2.3 Functional Requirements

1. User be able to select the inputs parameters:
  1.1. System must display inputs the following:
    1.1.1. Droplist selection for `Location`and `Type`
    1.1.2. Slider election for `Remaining lease years`, `Floor Area` and `Storey Range`
  1.2 System must display `Get Quotation` button  for user to confirm their inputs
    1.2.1. `Get Quotation` button should "unlock" when all 5 inputs fulfilled else disable
  1.3 After `Get Quotation` button is pressed, System must display the following:
    1.3.1 Predicted Price along with weather forecast on the bottom of the web UI
  1.4 After displaying result, User should be able to make the next enquery.
    1.4.1 System should lock all inputs until result is displayed

<!-- pagebreak -->

# 5. Non-functional Requirements

## 5.1 Usability

- The system downtime should not exceed 5 hours annually
- System should be user friendly such that no manual is required to navigate the web UI
- Estimated prices shown in Singapore Dollars (SGD) with precision up to 2 decimal places

## 5.2 Reliability

System should be able to :
- Reboot automatically in the event server rebooted
- Not crash despite invalid input from user

## 5.3 Performance

The system should make resale price prediction in 15-20 seconds

## 5.4 Supportability

System should run on web based to be able to run on any device

## 5.5 Security
To prevent any security breach, application is containerised

<!-- pagebreak -->

# Appendix A: Data Dictionary

| Term                 | Description                                                                                                         |
| -------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Frontend             | Refers to interface layer between user and our software application                                                 |
| Backend              | Application services which does not interact with user but responsible data manipulation                            |
| Services             | Backend components that perform particular task (example: model training, retrieve data from external source, etc.) |
| API                  | Serve as intermediary between Backend and external data source (such as www.data.gov.sg)                            |
| Real-time API        | Real-time exchange data between backend and external source                                                         |
| User                 | Refers to anyone that uses application                                                                              |
| Database             | A spreadsheet that includes the predicted price of the property                                                     |
| Property Price       | Predicted price of the property based on requirement ("Location", "HDB Type", "Floor Area", "Storey Range" and "Remaining Year of Lease")                      |
| Location of property | Location of the property (example: AngMoKio, Bishan, Bedok, etc.)                                                   |
| Type of property     | HDB Types (example: 2-room, 3-room, and 5-room, etc)                                                                |
| Year of lease        | Remaining year of the lease
| Storey Range       | The number of storeys
| Floor Area        | The floor area of the property                                                                                    |

<!-- pagebreak -->

# Appendix B: Analysis Models

## Use Case diagram
![UseCaseModel](/Workspace/Documentation/Lab5/UseCaseDiagram.png)
<!-- pagebreak -->

## Dialog Map (State Machine Diagram)
![DialogMap](/Workspace/Documentation/Lab5/DialogMap.png)
<!-- pagebreak -->

## UML Class Diagram
![EntityClassDiagram](/Workspace/Documentation/Lab5/EntityClassDiagram.png)
<!-- pagebreak -->

## Key boundary Classes and Control Classes
![KeyBoundaryAndControlClasses](/Workspace/Documentation/Lab5/KeyBoundaryAndControlClasses.png)
<!-- pagebreak -->

## Sequence Diagram: Predict Resale Price
![PredictResalePrice](/Workspace/Documentation/Lab5/sequence_diagrams/PredictResalePrice.png)
<!-- pagebreak -->

## Sequence Diagram: Display Weather Forecast
![DisplayWeatherForecast](/Workspace/Documentation/Lab5/sequence_diagrams/DisplayWeatherForecast.png)
<!-- pagebreak -->

## System Architecture
![SystemArchitecture](/Workspace/Documentation/Lab5/SystemArchitecture.png)
