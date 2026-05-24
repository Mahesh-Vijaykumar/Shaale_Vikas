# Shaale-Vikas

Shaale-Vikas is a transparent and citizen-driven Android application designed to seamlessly connect school administrators with potential donors, enabling the efficient listing and fulfillment of school micro-needs.

## Background
Government and rural schools often struggle to acquire immediate funding for essential "micro-needs" such as computer lab upgrades, library books, sports equipment, and basic infrastructure repairs. Due to the lack of a structured and transparent digital channel, these requirements frequently go unnoticed by alumni, local donors, and community members willing to help. 

Shaale-Vikas acts as a direct digital bridge between educational institutions and the community. Through the platform, school authorities can instantly publish detailed requirements, including cost estimates and descriptions, while donors can seamlessly browse these needs and submit financial pledges.

## Features
- **Needs Publisher**: School authorities can publish detailed requirements including cost estimates, descriptions, and images.
- **Donor Dashboard**: Users can view all active school needs with dynamic progress bars illustrating the amount pledged versus the total estimated cost.
- **Pledge Tracking System**: Donors can commit funds through a secure dialog, safely recording the transaction against the specific micro-need.
- **Real-Time Funding Status**: Firebase Firestore provides real-time synchronization of funding progress across all user devices.
- **Secure Authentication**: Firebase Authentication ensures secure login via mobile OTP verification, restricting pledge capabilities to verified users.

## Technologies Used
- **Language**: Kotlin
- **Architecture**: MVVM (Model-View-ViewModel) Architecture
- **UI/Layouts**: XML layouts with ViewBinding and Material Design guidelines
- **Backend/Database**: Firebase Firestore (NoSQL cloud database)
- **Authentication**: Firebase Authentication (Phone OTP)
- **Asynchronous Programming**: Kotlin Coroutines

## Project Architecture
The application implements an MVVM architecture pattern for clear separation of concerns. Firebase Firestore serves as the cloud database, utilizing Firestore transactions to securely update pledged amounts and prevent data inconsistencies during concurrent pledges. 
