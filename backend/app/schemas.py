from pydantic import BaseModel


class ProblemResponse(BaseModel):
    id: int
    title: str
    description: str
    code_snippet: str
    expected_output: str
    function_name: str

    class Config:
        from_attributes = True


class SubmissionRequest(BaseModel):
    problem_id: int
    user_code: str


class SubmissionResponse(BaseModel):
    status: str  # "passed", "failed", or "error"
    message: str
    output: str | None = None
