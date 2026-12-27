import pandas as pd
from data_quality.profiling import DataProfiler


def test_overview():
    # Arrange
    df = pd.DataFrame ({ 
            "name": ["Alice", "Bren", "Jackson"],
            "age": [30,40,50]
    })

    profiler=DataProfiler(df)
    
    # Act
    result = profiler.overview()
    

    # Assert  
    assert  result["rows"] == 3 
    assert  result["columns"] == 2
    assert  result["total_cells"] == 6

def test_schema():
    
    # Arrange
    df = pd.DataFrame ({ 
            "name": ["Alice", "Bren", "Jackson"],
            "age": [30,40,50]
    })

    profiler=DataProfiler(df)
    
    # Act
    result = profiler.schema()
    

    # Assert  
    assert result["column_name"].tolist() == ["name", "age"]
    assert result["column_position"].tolist() == [0, 1]
    assert result["data_type"].tolist() == ["str", "int64"]
    assert result["has_missing"].tolist() == [False, False]

def test_missing_values():
    # Arrange
     
    df = pd.DataFrame ({ 
        "name": ["Alice", "Bren", "Jackson"],
        "age": [30,40,50] })

    profiler = DataProfiler(df)

    # Act
    result = profiler.missing_values() 

    # Assert
    assert result["column_name"].tolist() == ["name", "age"]
    assert result["total_count"].tolist() == [3,3]
    assert result["missing_count"].tolist() == [0,0]
    assert result["missing_pct"].tolist()  ==[0.0 ,0.0 ] 
    assert result["non_null_count"].tolist()  == [3,3]


def test_uniqueness():
        
    # Arrange
    df = pd.DataFrame ({ 
        "name": ["Alice", "Alice", "Jackson"],
        "age": [30,40,50]
    })
    
    profiler=DataProfiler(df)
        
    # Act
    result = profiler.uniqueness()
  
    # Assert 
    assert result["unique_count"].tolist() == [2,3]
    assert result["non_null_count"].tolist() == [3,3]
    assert result["unique_pct"].tolist() == [66.66666666666666, 100]
    assert result["is_unique"].tolist() == [False,True]

def test_duplicates():
        
    # Arrange
    df = pd.DataFrame({
    "name": ["Alice", "Alice", "Jackson", "Bob"],
    "age": [30, 30, 50, 40]
    })
    
    profiler=DataProfiler(df)
        
    # Act
    result = profiler.duplicates()
        
    
    # Assert
    assert result["total_count"] == 4 
    assert result["duplicate_count"] == 1
    assert result["duplicate_pct"] == 25.0
    assert result["distinct_count"] == 3
    

def test_numeric_summary():

    # Arrange
    df = pd.DataFrame ({ 
        "name": ["Alice", "Bren", "Jackson"],
        "age": [30,40,50]})
    
    profiler=DataProfiler(df)
        
    # Act
    result = profiler.numeric_summary()

    # Assert

    assert result.loc["age", "count"] == 3
        

def test_categorical_summary():

    # Arrange
    df = pd.DataFrame ({ 
        "name": ["Alice", "Bren", "Jackson"],
        "age": [30,40,50]})
    
    profiler=DataProfiler(df)
        
    # Act
    result = profiler.categorical_summary()
        

def test_text_summary():

    # Arrange
    df = pd.DataFrame ({ 
        "name": ["Alice", "Bren", "Jackson"],
        "age": [30,40,50]})
    
    profiler=DataProfiler(df)
        
    # Act
    result = profiler.text_summary()
        

def test_correlation():

    # Arrange
    df = pd.DataFrame ({ 
        "name": ["Alice", "Bren", "Jackson"],
        "age": [30,40,50]})
    
    profiler=DataProfiler(df)
        
    # Act
    result = profiler.correlations()
        

def test_profile():

    # Arrange
    df = pd.DataFrame ({ 
        "name": ["Alice", "Bren", "Jackson"],
        "age": [30,40,50]
    })
    
    profiler=DataProfiler(df)
        
    # Act
    result = profiler.profile()