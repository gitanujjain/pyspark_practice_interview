# pyspark_practice_interview
### EY interview Question Program_1.py 
### read The data create The data frame program_2.py
### Progam_4.py
### Pyspark create the new columns for the first name and last name from email and also create The full name program_5.py
### Program - 6:
    Find Employees Earning More Than Their Manager
### program - 7 
    Find the names of customers who have placed more than one order and the total amount they have spent in each order.
***

**Title:** Data Engineer interview at Publicis Sapient (4.5 YOE) – exact questions asked

Sharing this for anyone prepping for a DE role at Publicis Sapient. These are the exact questions asked during the technical round.

***

**1. Can you briefly introduce yourself in terms of what all things you have worked with?**

***

**2. Can you talk about your recent project?**

- What type of sources were there?

- Can you name a few tools whose APIs you used?

- So these APIs were given by the source team or you people built it?

- And what was the auth you used for this?

- Did you connect to SharePoint?

- And SharePoint was not configured with MFA?

- So let's be very specific — for the SharePoint, have you built any pipeline?

- So orchestration is something you took care of?

- In terms of API, was ingestion also done by the other team?

***

**3. So how did you handle the different JSON responses? Let's say today you are getting 100 key values, tomorrow you are getting 105. What approach did you use here?**

- And where did you define all the schema?

- Other than API and SharePoint, any other sources you worked with?

***

**4. You mentioned something about a PII deletion pipeline. Can you talk about that?**

- Where were the logs getting stored?

- Which warehouse?

- How did you achieve this masking part?

- How does MD5 work?

- For a given input, every time if we run this algorithm, will it create the same hashing value?

- And what is the volume size you have tested this?

- Did you see the values getting repeated?

- Even for dedupe data, have you seen any pattern anytime wherein the keys have started repeating?

- And who along with you? Other than you, were there any other developers involved in this?

***

**5. What all services you have worked in Azure?**

- In production you have worked on Data Factory?

- Can you talk about what was the source and how did you use Data Factory there?

- What was the runtime you have used for this?

- Can you talk about something on the Integration Runtime in Azure?

- In your case, what runtime was it?

- In which scenario do we have to go for self-hosted?

***

**6. Your profile talks about Databricks as well. You have worked on Databricks?**

- Can you talk about how we design a job or a process in Databricks based on your knowledge?

- What is it called in Databricks terminology — this parent-child relationship you are referring to?

- Do you know anything on workflow, tasks, all those things? What is a workflow?

- So you have the jobs in the notebook — what next?

- What are the different types of computes we have in Databricks?

- Do you know what are the different types of clusters?

***

**7. What was the use case wherein you have used DBT?**

***

**8. Do you know what are the different types of schemas we have in Snowflake?**

- Do you know what is star schema?

- Have you worked with data modeling anytime?

***

**9. Currently have you worked on distributed processing? Anything you know on Spark?**

- Can you help me understand any optimization you know in Spark?

- Caching happens at driver level or executor level?

- What is the definition of a small table [for broadcast join]?

- Any other thing you know [for Spark optimization]?

- What is the difference between coalesce and repartition?

- If given a chance, would you be able to manage with Spark?

***

**10. You have mentioned Kafka in your profile.**

- You worked on both sides — producer and consumer both?

- And was it the native Kafka APIs or the structured one?

- You know what is checkpointing in Kafka?

- Do you know what is offset in Kafka?

***

**11. I have a table A with one column ID and three rows: 5, 6, 5. I have another table B with the same ID column and two rows: 5, 5. Can you help me with all the possible joins and the number of rows returned?**

***

**12. I have one customer table and one order table. I want to get the list of customers who have not placed any order.**

- Any other way of doing this?

***

**13. Which programming language are you comfortable with? Can you take your name as input and print the number of vowels?**

- Any other way of doing this?

- So what is the complexity here?

- And why do you say that?

- Can you reverse and just print it? Don't use any predefined functions in the same code.

- Any other way of doing this?

- Can we use the same loop and try to achieve it? You're already in a loop, right?

***

**14. I want to design a data platform wherein we are getting data from multiple sources — SharePoint, API, OLAP systems like Snowflake or S3, OLTP systems like Oracle and MySQL, and files. Come up with a solution using Azure services that could cater to all these different use cases.**

- Which service are you planning to use for each of the clusters you are doing?

- Only Data Factory you are planning to use, right? You're not exploring other services?

- What are the limitations with Azure Data Factory?

- On volume level — have you faced any challenges? Azure Data Factory has certain limitations, right? It doesn't process beyond a certain record count.

# SQL Problem
## Linkedin Nishant Kumar
### Problem- 45:Visa (Medium Level) #SQL Interview Question — Solution: 
    Identify the top 3 areas with the highest customer density. Customer density = (total number of unique customers in the area / area size). Your output should include the area name and its calculated customer density.
### Problem - 44: Amazon (Hard Level) #SQL Interview Question — Solution
    You are given the table with titles of recipes from a cookbook and their page numbers. You are asked to represent how the recipes will be distributed in the book.
    Produce a table consisting of three columns: left_page_number, left_title and right_title. The k-th row (counting from 0), should contain the number and the title of the page with the number 2×k in the first and second columns respectively, and the title of the page with the number 2×k+1 in the third column.
    Each page contains at most 1 recipe. If the page does not contain a recipe, the appropriate cell should remain empty (NULL value). Page 0 (the internal side of the front cover) is guaranteed to be empty.