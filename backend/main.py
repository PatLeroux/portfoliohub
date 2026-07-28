from fastapi import FastAPI

app = FastAPI(
    title="PortfolioHub API",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"message": "PortfolioHub API"}


@app.get("/health")
def health():
    return {"status": "ok"}