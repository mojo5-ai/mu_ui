import React, { useState } from 'react';
import Header from './components/Header';
import SearchBar from './components/SearchBar';
import Nav from './components/Nav';
import Banner from './components/Banner';
import Category from './components/Category';
import Products from './components/Products';
import Footer from './components/Footer';

function App() {
  const [searchQuery, setSearchQuery] = useState('');

  const handleSearch = (query) => {
    setSearchQuery(query);
    console.log('搜索:', query);
  };

  return (
    <div className="min-h-screen flex flex-col">
      <Header />
      <SearchBar onSearch={handleSearch} />
      <Nav />
      <main className="flex-grow">
        <Banner />
        <Category />
        <Products />
      </main>
      <Footer />
    </div>
  );
}

export default App;