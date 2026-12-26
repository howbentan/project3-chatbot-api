## 1. What It Is
This is a chatbot that allows me to use it from the web and it is ran on Render. 
## 2. How it Works
/start in the domain itself gives you a generic ID. we have used POST method here so that no user can copy other user's id from the address itself. /chat allows us to talk to the Gemini model that has been called in each request. Each person gets its own notebook through the secrets keyword, in which it generates a 16 number random token that is different for each user. 

It also works by sending a message from my phone first, to Render, then to the code, it checks for existing visitor code and message limits. It then saves it to a notebook and is sent to the AI, along with a reply back from it. 
## How to Run It
## 2A: Create .env file
.env file would contain the AI API key. 

## 2B: Run Commands
 docker build -t chatbot-api .  
 docker run --rm -p 8000:8000 --env-file .env chatbot-api
then open http://127.0.0.1:8000/docs

## 3. Decisions I Made
we used secrets here, that creats a long random code. For the purpose of saving histories in chat, we created a histories dictionary, which is essentially a notebook that contains past chat histories of all users. The random code is purposed to avoid people from guessing, WE used POST here to keep the code out of the address, so it is harder for other people to copy the address here. requiements.txt goes in first due to the fact that whena  line changes, Docker will redo that line and everything after it. Since requirements.txt is only purposed to specify the specifications of the files, it would not need changes regularly. therefore, the slwo install goes before main.py. A message limit is also added, which is about 10 messages per person, and 200 for everyone altogether. 
## 4. What it cannot do yet.
A database would fix it. A login page would help so that whoever gets my code still needs a password to accesss. 