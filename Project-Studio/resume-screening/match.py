"""Candidate-facing fictional skill matching; not a hiring decision tool."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def compare(job, resume):
    matrix = TfidfVectorizer(ngram_range=(1,2),stop_words="english").fit_transform([job,resume])
    return float(cosine_similarity(matrix[0],matrix[1])[0,0])

if __name__ == "__main__":
    job = "Python SQL pandas data analysis reporting"
    for sample in ["Python SQL pandas data analysis", "Java web development React", "SQL reporting Excel"]:
        print(sample, "text similarity:", round(compare(job,sample),3))
    print("Similarity measures vocabulary overlap, not qualifications or hiring suitability.")
