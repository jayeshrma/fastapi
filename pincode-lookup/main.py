from fastapi import FastAPI

app = FastAPI(
    title="Pincode Lookup API",
    description="API that gives city and state from indian pincodes"
)

@app.get("/")
def root():
    return {"message":"pincode lookup api"}