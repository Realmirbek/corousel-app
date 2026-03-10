export const useApi = () => {
  const config = useRuntimeConfig()
  const base = config.public.apiBase

  const getCarousels = () => $fetch(`${base}/carousels`)
  const getCarousel = (id: string) => $fetch(`${base}/carousels/${id}`)
  const createCarousel = (data: any) => $fetch(`${base}/carousels`, { method: 'POST', body: data })
  const updateCarousel = (id: string, data: any) => $fetch(`${base}/carousels/${id}`, { method: 'PATCH', body: data })
  const updateDesign = (id: string, data: any) => $fetch(`${base}/carousels/${id}/design`, { method: 'PATCH', body: data })
  const deleteCarousel = (id: string) => $fetch(`${base}/carousels/${id}`, { method: 'DELETE' })

  const getSlides = (carouselId: string) => $fetch(`${base}/carousels/${carouselId}/slides`)
  const updateSlide = (carouselId: string, slideId: string, data: any) =>
    $fetch(`${base}/carousels/${carouselId}/slides/${slideId}`, { method: 'PATCH', body: data })

  const createGeneration = (carouselId: string) =>
    $fetch(`${base}/generations`, { method: 'POST', body: { carousel_id: carouselId } })
  const getGeneration = (id: string) => $fetch(`${base}/generations/${id}`)

  const createExport = (carouselId: string) =>
    $fetch(`${base}/exports`, { method: 'POST', body: { carousel_id: carouselId } })
  const getExport = (id: string) => $fetch(`${base}/exports/${id}`)

  const uploadAsset = (file: File) => {
    const form = new FormData()
    form.append('file', file)
    return $fetch(`${base}/assets/upload`, { method: 'POST', body: form })
  }

  return {
    getCarousels, getCarousel, createCarousel, updateCarousel,
    updateDesign, deleteCarousel, getSlides, updateSlide,
    createGeneration, getGeneration, createExport, getExport, uploadAsset
  }
}