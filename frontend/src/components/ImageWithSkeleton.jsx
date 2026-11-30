import React, { useEffect, useState } from 'react';

export default function ImageWithSkeleton({
  src,
  alt = '',
  containerClassName = '',
  imgClassName = '',
}) {
  const [isLoaded, setIsLoaded] = useState(false);
  const [hasError, setHasError] = useState(false);

  useEffect(() => {
    setIsLoaded(false);
    setHasError(false);
  }, [src]);

  if (!src || hasError) return null;

  return (
    <div className={`relative w-full overflow-hidden ${containerClassName}`}>
      {!isLoaded && (
        <div
          aria-hidden="true"
          className="relative h-[260px] w-full overflow-hidden rounded-lg bg-gray-200 sm:h-[300px]"
        >
          <div className="celrevive-shimmer" />
        </div>
      )}

      <img
        src={src}
        alt={alt}
        onLoad={() => setIsLoaded(true)}
        onError={() => {
          setHasError(true);
          setIsLoaded(true);
        }}
        className={`${
          isLoaded ? 'block' : 'pointer-events-none absolute inset-0 opacity-0'
        } ${imgClassName}`}
      />
    </div>
  );
}