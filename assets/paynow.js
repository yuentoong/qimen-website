// Builds a PayNow QR payload (the SGQR / EMVCo format that Singapore banking apps scan).
// The amount and reference are filled in, so the client only has to scan and confirm.
// Usage: PayNow.payload({ mobile: '+6588589988', amount: 146, ref: 'QM Jane Tan' })
(function () {
  function field(id, value) {
    const v = String(value);
    return id + String(v.length).padStart(2, '0') + v;
  }
  // CRC-16/CCITT-FALSE, as required by the EMVCo QR standard
  function crc16(str) {
    let crc = 0xffff;
    for (let i = 0; i < str.length; i++) {
      crc ^= str.charCodeAt(i) << 8;
      for (let j = 0; j < 8; j++) crc = crc & 0x8000 ? ((crc << 1) ^ 0x1021) & 0xffff : (crc << 1) & 0xffff;
    }
    return crc.toString(16).toUpperCase().padStart(4, '0');
  }
  function payload({ mobile, amount, ref, editable = false, name = 'NA' }) {
    const merchant = field('00', 'SG.PAYNOW') + field('01', '0') + field('02', mobile) + field('03', editable ? '1' : '0');
    const cleanRef = String(ref || '').replace(/[^A-Za-z0-9 ]/g, '').trim().slice(0, 25) || 'QM';
    let p = field('00', '01') + field('01', '12') + field('26', merchant) + field('52', '0000') + field('53', '702') +
      field('54', Number(amount).toFixed(2)) + field('58', 'SG') + field('59', name) + field('60', 'Singapore') +
      field('62', field('01', cleanRef));
    p += '6304';
    return p + crc16(p);
  }
  window.PayNow = { payload, crc16 };
})();
