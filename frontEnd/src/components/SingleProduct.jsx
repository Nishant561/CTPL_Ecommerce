import { useQuery } from '@tanstack/react-query'
import React, { useEffect, useState } from 'react'
import { productService } from '../api/productServices'
import { useParams } from 'react-router-dom';
import axios from 'axios';

function SingleProduct() {

   const { id } = useParams();

const { data: product, isLoading, isError } = useQuery({
  queryKey: ["product", id], 
  queryFn: () => axios.get(`http://localhost:8080/api/product/${id}`).then(res => res.data)
});

console.log(product)

//     const[currentItem , setCurrentItem] = useState(null);

//       useEffect(() => {
//     if (product?.items?.length > 0) {
//       setCurrentItem(product.items[0]);
//     }
//   }, [product]);

//   if (isLoading) return <div>Loading...</div>;
//   if (isError) return <div>Error loading product</div>;


  return (
    <>
        <div className='main-container'>

                <div className='grid grid-cols-[65%_35%] gap-5'>
                        <div className='max-w-full'>
                                {/* <img src={currentItem.productImageUrl} /> */}
                        </div>
                        <div>

                        </div>

                </div>



        </div>

    
    </>
  )
}

export default SingleProduct