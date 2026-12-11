# Project-1-CISC-121
**Shuttle stop crowd ranking.**
This contains a list of campus stops with estimates containing crowd names and the crowd count. 
Merge sort: In order to determine where an additional shuttle bus should be sent depending on the number of students waiting at each stop, I decided to develop a shuttle stop number ranking system using Merge sort for my project. Because merge sort effectively arranges shuttle stops in descending order, it has a time complexity of O(n log n). Visualizing each step of the sorting process is also made simpler by its divide-and-conquer strategy. Without taking into account variables like distance, bus capacity, or schedule, my app makes the assumption that the busiest shuttle stop should get the additional shuttle bus. The application requires at least one shuttle stop, proper stop names, and non-negative numbers even though merge sort does not require the data to be internally sorted. If these requirements are not met, the validator checks the input and shows an error message. Green indicates stops that have been added to the combined list, orange indicates the right sublist, and blue indicates the left sublist during Gradio simulation. Before getting the final rating and shuttle recommendation, users can watch the division, comparison, and merging phases. Without using built-in sorting routines, I constructed merge sort using recursion, list slicing, loops, and comparisons.

<img width="865" height="496" alt="Screenshot 2026-12-11 at 2 20 39 PM" src="https://github.com/user-attachments/assets/99613de4-58d8-4b30-95d2-97cf45f240e1" />
<img width="848" height="647" alt="Screenshot 2026-12-11 at 2 21 14 PM" src="https://github.com/user-attachments/assets/8efde5ec-da95-4c49-bb61-600064b9e011" />
<img width="812" height="575" alt="Screenshot 2026-12-11 at 2 21 31 PM" src="https://github.com/user-attachments/assets/a9ee36f7-2d15-422c-a10a-9cb72fd585e6" />
<img width="800" height="532" alt="Screenshot 2026-12-11 at 2 21 46 PM" src="https://github.com/user-attachments/assets/42dbc89e-36ba-4d7a-b1cc-4a167bf7147f" />
<img width="776" height="554" alt="Screenshot 2026-12-11 at 2 22 10 PM" src="https://github.com/user-attachments/assets/e7a1f46d-d629-4a60-b1b8-ed3359d98f24" />
<img width="857" height="568" alt="Screenshot 2026-12-11 at 2 22 25 PM" src="https://github.com/user-attachments/assets/38d15b2e-e776-4644-a75d-a7363dd3bf57" />
<img width="797" height="550" alt="Screenshot 2026-12-11 at 2 22 42 PM" src="https://github.com/user-attachments/assets/ce2dbb8e-3cfe-4ebb-98b9-8ace258329bd" />
<img width="776" height="505" alt="Screenshot 2026-12-11 at 2 22 57 PM" src="https://github.com/user-attachments/assets/8c13c692-7c0a-47f0-9db3-a1382d05b7e0" />
<img width="777" height="646" alt="Screenshot 2026-12-11 at 2 23 15 PM" src="https://github.com/user-attachments/assets/a704eda3-a8fa-40f9-9cb2-5ae8deccddcf" />
<img width="812" height="648" alt="Screenshot 2026-12-11 at 2 23 35 PM" src="https://github.com/user-attachments/assets/e56c7eac-c98c-4977-960d-09d26b7ba2fc" />
<img width="763" height="658" alt="Screenshot 2026-12-11 at 2 23 53 PM" src="https://github.com/user-attachments/assets/0e2f678a-19ac-4092-8ed9-8c041784635e" />
<img width="788" height="645" alt="Screenshot 2026-12-11 at 2 24 22 PM" src="https://github.com/user-attachments/assets/d96cebeb-5cbb-433c-a916-e45e5e0d8f92" />
<img width="798" height="634" alt="Screenshot 2026-12-11 at 2 24 48 PM" src="https://github.com/user-attachments/assets/d0d78cc6-300a-4b99-9f88-92d6eedc1c14" />

**Computational Thinking:**

**Decomposition:** Start by creating a list of shuttle stop names and the crowd number at each stop. Each crowd number is positive. Name a function that will divide the list of shuttle stops into smaller lists. Another function should compare the crowd numbers, combine the lists in descending order, identify the busiest stop, and recommend where an extra shuttle should be sent.
**Pattern recognition:** Each stop contains a stop name and crowd number. The shuttle stops repeatedly and will divide into 2 halves until each list contains one or reaches 0 stops. During the merging, the algorithm will repeatedly compare the crowd numbers of 2 shuttle stops and use index [1] of each type.
**Abstraction:** the information that is necessary is the shuttle name and the crowd number.
**Algorithm design:** Begin with the input if the shuttle stops and the number of people at each stop; then you will check for missing names and if they have invalid numbers like negatives. It will display an error if it's incorrect, merge-sort the correct ones, then divide the list into smaller lists and repeat until it reaches one number, at which point it will start merging them in descending order. 

<img width="1000" height="1415" alt="JPEG image-4E48-8BAA-DE-0" src="https://github.com/user-attachments/assets/15c7ef87-fada-41d3-b667-a9ed34498586" />

**Steps to run Local**
1. Download the project flies from github
2. open the terminal in the project folder
3. Then you install the required library using pip install -r requirements.txt.
4. Then run the program using python Project2_Tharshika_CISC121.py
5. Open the URL displayed in the terminal to access the simulation

**Requiremnets**
- python 3
- Gradio

**Online Simulation**
- Can see the simulation using this link below
https://project-1-cisc-121-2.onrender.com/

**Testing**
  
- I tested it with only one shuttle stops containing a values with showed an error
  
<img width="737" height="634" alt="Screenshot 2026-12-11 at 4 51 59 PM" src="https://github.com/user-attachments/assets/6c952b84-1a37-4e9e-81f0-0279b450c58f" />

- Also tested it with different numbers at the different shuttle stops to see if another stop had a higher one then before to see if it would change to the new one

<img width="752" height="611" alt="Screenshot 2026-12-11 at 4 52 24 PM" src="https://github.com/user-attachments/assets/0d201f72-6fb3-4ec1-94a4-1bc16a9f165a" />
<img width="743" height="565" alt="Screenshot 2026-12-11 at 4 52 53 PM" src="https://github.com/user-attachments/assets/dca83a05-f5af-4692-9e8c-33f9d803f20f" />
<img width="753" height="554" alt="Screenshot 2026-12-11 at 4 53 14 PM" src="https://github.com/user-attachments/assets/e182a1d1-63f3-4a8e-ada4-744eb49a240a" />
<img width="769" height="535" alt="Screenshot 2026-12-11 at 4 53 27 PM" src="https://github.com/user-attachments/assets/3f29d236-5821-4aa3-98f8-1d1260b97487" />
<img width="738" height="534" alt="Screenshot 2026-12-11 at 4 53 47 PM" src="https://github.com/user-attachments/assets/74a195ec-bc56-4110-acc2-b0976ebd082b" />
<img width="743" height="654" alt="Screenshot 2026-12-11 at 4 54 05 PM" src="https://github.com/user-attachments/assets/98769c27-22d8-470f-b077-f109d1e4f8d3" />
<img width="761" height="655" alt="Screenshot 2026-12-11 at 4 54 23 PM" src="https://github.com/user-attachments/assets/67c4f526-4ba0-4a7b-bbb3-1e0ff6a1ec8f" />
<img width="758" height="648" alt="Screenshot 2026-12-11 at 4 54 43 PM" src="https://github.com/user-attachments/assets/b63ac206-3fe7-49a6-ba05-5c52164d909f" />
<img width="734" height="616" alt="Screenshot 2026-12-11 at 4 55 05 PM" src="https://github.com/user-attachments/assets/802f88ef-24fd-44a2-9952-4373ca4fd6e5" />

**Sources that were used to help with this project**

https://chatgpt.com/share/6b1c74b9-f6b0-83e9-9d5d-6757c8b68d71

https://www.geeksforgeeks.org/dsa/merge-sort/
