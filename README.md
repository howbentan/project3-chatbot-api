## 1. What It Is
This is a chatbot that allows me to use it from the web and it is ran on Render. 
## 2. How to Run It
/start in the domain itself gives you a generic ID. we have used POST method here so that no user can copy other user's id from the address itself. /chat allows us to talk to the Gemini model that has been called in each request. Each person gets its own notebook through the secrets keyword, in which it generates a 16 number random token that is different for each user. 

## 2A: Create .env file
.env file would contain the AI API key. 

## 2B: Run Commands
 docker build -t chatbot-api .  
 docker run --rm -p 8000:8000 --env-file .env chatbot-api
then open http://127.0.0.1.8000/docs

## 3. Decisions I Made
we used secrets here, that creats a long random code. For the purpose of saving histories in chat, we created a histories dictionary, which is essentially a notebook that contains past chat histories of all users. The random code is purposed to avoid people from guessing, WE used POST here to keep the code out of the address, so it is harder for other people to copy the address here. requiements.txt goes in first due to the fact that whena  line changes, Docker will redo that line and everything after it. Since requirements.txt is only purposed to specify the specifications of the files, it would not need changes regularly. therefore, the slwo install goes before main.py. It also included 2 message limits accumulated across users, so they may not create new accounts to access the model infinitely.
## 4. What it cannot do yet.
There is no notebook reset, no login page and no limit on how many messages can be sent by a single perosn. 