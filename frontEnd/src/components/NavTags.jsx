import { useQuery } from '@tanstack/react-query';
import React, { useRef } from 'react'
import { Link } from 'react-router-dom'
import { productService } from '../api/productServices';

function NavTags() {


    const scrollRef = useRef(null);

    const{
      data: category,
      isLoading,
      isError
    } = useQuery({
      queryKey:['category'],
      queryFn:productService.getAllCategory
    });
  
  const handleWheel = (e) => {
    e.preventDefault(); 
    scrollRef.current.scrollLeft += e.deltaY; 
  };

  
if(isLoading) return <div>Loading....</div>
if(isError) return <div>Error....</div>

  return (
    <>
        <div
      ref={scrollRef}
      onWheel={handleWheel}
      className="mx-auto max-w-7xl py-3  shadow-bottom "
    >
      <ul className="w-full flex gap-3 overflow-x-auto scrollbar-hide">
        {category.map((tag) => (
          <li key={tag.productCategoryId} className="bg-gray-200 px-3 py-1 rounded whitespace-nowrap">
            <Link
              to="#"
              className="cursor-pointer"
            >
              {tag.productCategoryTitle}
            </Link>
          </li>
        ))}
      </ul>
    </div>
    
    
    </>
  )
}

export default NavTags