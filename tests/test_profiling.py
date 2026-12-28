import pandas as pd
import pytest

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
    assert result.loc["age", "mean"] == 40
    assert result.loc["age", "std"] == 10
    assert result.loc["age", "min"] == 30
    assert result.loc["age", "max"] == 50
    assert result.loc["age", "25%"] == 35
    assert result.loc["age", "50%"] == 40
    assert result.loc["age", "75%"] == 45

    # non-numerical columns are excluded
    assert "name" not in result.index

    # Verify dimensions of df
    assert result.shape == (1, 8)

    # For floating-point comparisons
    assert result.loc["age", "std"] == pytest.approx(10)

def test_numeric_summary_no_numeric_columns():

    # Arrange
    df = pd.DataFrame ({ 
        "name": ["Alice", "Bren", "Jackson"]})
        
    profiler=DataProfiler(df)
            
    # Act
    result = profiler.numeric_summary()
    
    # Assert
    assert result.empty
    assert isinstance(result, pd.DataFrame)
    assert result.shape == (0, 0)
        

def test_categorical_summary():

    # Arrange
    df = pd.DataFrame ({ 
        "name": ["Alice", "Bren", "Jackson"],
        "age": [30,40,50]})
    
    profiler=DataProfiler(df)
        
    # Act
    result = profiler.categorical_summary()

    # Assert
    assert result.loc["name", "count"] == 3
    assert result.loc["name", "unique"] == 3
    assert result.loc["name", "top"] == "Alice"
    assert result.loc["name", "freq"] == 1
    
    # numerical columns are excluded
    assert "age" not in result.index

    # Verify dimensions of df
    assert result.shape == (1, 4)

def test_categorical_summary_no_categorical_columns():
    pass

def test_text_summary():

    # Arrange
    df = pd.DataFrame ({ 
        "name": ["Alice", "Bren", "", "   "],
        "age": [30,40,50, 60]})
    
    profiler=DataProfiler(df)
        
    # Act
    result = profiler.text_summary()

    # Assert
    assert result.loc[0, "column_name"] == "name"
    assert result.loc[0, "min_length"] == 0
    assert result.loc[0, "max_length"] == 5
    assert result.loc[0, "avg_length"] == pytest.approx(3.0)
    assert result.loc[0, "empty_count"] == 1
    assert result.loc[0, "blank_count"] == 2
    assert result.loc[0, "whitespace_count"] == 1
        

def test_correlation():

    # Arrange
    df = pd.DataFrame({
        "name": ["Alice", "Bren", "Jackson"],
        "age": [30, 40, 50],
        "salary": [30000, 40000, 50000]
    })
    
    profiler=DataProfiler(df)
        
    # Act
    result = profiler.correlations()

   # Assert
    assert result.loc["age", "salary"] == pytest.approx(1.0)
    assert result.loc["salary", "age"] == pytest.approx(1.0)

    assert result.loc["age", "age"] == pytest.approx(1.0)
    assert result.loc["salary", "salary"] == pytest.approx(1.0)

    assert "name" not in result.index
    assert "name" not in result.columns

    assert result.shape == (2, 2)


def test_correlations_negative():
    pass

def test_correlations_no_numeric_columns():
    pass

def test_correlations_spearman():
    pass


        

def test_profile():

    # Arrange
    df = pd.DataFrame({
        "name": ["Alice", "Bren", "Jackson"],
        "age": [30, 40, 50]
    })

    profiler = DataProfiler(df)

    # Act
    result = profiler.profile()

    # Assert

    # The result is a dictionary
    assert isinstance(result, dict)

    # The dictionary contains nine keys
    assert len(result) == 9

    # All expected keys are present
    expected_keys = {
        "overview",
        "schema",
        "missing_values",
        "uniqueness",
        "duplicates",
        "numeric_summary",
        "categorical_summary",
        "text_summary",
        "correlations"
    }

    assert set(result.keys()) == expected_keys

    # Verify overview
    assert result["overview"]["rows"] == 3
    assert result["overview"]["columns"] == 2
    assert result["overview"]["total_cells"] == 6

    # Verify consistency with individual profiling methods
    pd.testing.assert_frame_equal(
        result["numeric_summary"],
        profiler.numeric_summary()
    )

    pd.testing.assert_frame_equal(
        result["categorical_summary"],
        profiler.categorical_summary()
    )
