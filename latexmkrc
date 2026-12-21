# Engine for Basa Jawa; give the engine explicitly in content subdirectories.
$pdf_mode = 1;

# Keep source filenames; identify this language on every output.
$jobname = '%A-jv';

add_cus_dep('glo','gls',0,'olp_glossary');
sub olp_glossary {
  return system('makeglossaries', $_[0]);
}
