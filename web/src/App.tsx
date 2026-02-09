import { Route, Routes } from "react-router-dom";

import ReleaseGenerator from "./routes/ReleaseGenerator";
import ReleasePreview from "./routes/ReleasePreview";

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<ReleaseGenerator />} />
      <Route path="/panel" element={<ReleaseGenerator />} />
      <Route path="/release/:slug" element={<ReleasePreview />} />
      <Route path="*" element={<ReleaseGenerator />} />
    </Routes>
  );
}
