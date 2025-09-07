import React, { useState } from 'react';
import axios from 'axios';

const CollegeRecommendation: React.FC = () => {
  const [marks, setMarks] = useState('');
  const [course, setCourse] = useState('');
  const [results, setResults] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    if (!marks || !course) {
      alert('Please enter both Marks and Course');
      return;
    }

    setLoading(true);

    try {
      const response = await axios.get('http://127.0.0.1:8000/recommend_colleges', {
        params: { marks: parseInt(marks), course: course }
      });

      if (response.data.status === 'success') {
        setResults(response.data.recommendations);
      } else {
        setResults([]);
        alert(response.data.message);
      }
    } catch (error) {
      console.error('Error fetching recommendations:', error);
      alert('Failed to get recommendations.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: '20px' }}>
      <h2>College Recommendation</h2>
      <input
        type="text"
        placeholder="Enter Marks"
        value={marks}
        onChange={(e) => setMarks(e.target.value)}
        style={{ margin: '10px', padding: '8px' }}
      />
      <input
        type="text"
        placeholder="Enter Course (e.g., B.Sc IT)"
        value={course}
        onChange={(e) => setCourse(e.target.value)}
        style={{ margin: '10px', padding: '8px' }}
      />
      <button onClick={handleSubmit} style={{ padding: '10px 20px' }}>
        {loading ? 'Loading...' : 'Get Recommendations'}
      </button>

      {results.length > 0 && (
        <div style={{ marginTop: '20px' }}>
          <h3>Recommended Colleges:</h3>
          <ul>
            {results.map((college, index) => (
              <li key={index}>
                {college['College Name']} - {college['Location']} ({college['Course']})
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default CollegeRecommendation;
