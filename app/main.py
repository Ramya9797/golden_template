from fastapi import FastAPI, UploadFile, File

from app.validator import validate_yaml

from app.ai_reviewer import review_yaml


app = FastAPI()



@app.post("/upload")
async def upload(file: UploadFile = File(...)):


    content = await file.read()


    # Step 1:
    # Validate YAML

    result = validate_yaml(content)



    # Step 2:
    # Send problems to AI

    if not result["valid"]:


        ai_response = review_yaml(
            result["findings"]
        )


        result["AI_review"] = ai_response



    return result