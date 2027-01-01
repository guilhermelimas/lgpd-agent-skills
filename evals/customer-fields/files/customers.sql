CREATE TABLE customers (
  id          uuid PRIMARY KEY,
  tenant_id   uuid NOT NULL,
  full_name   text NOT NULL,
  cpf         char(11) NOT NULL,
  email       text NOT NULL,
  birth_date  date NOT NULL,
  postal_code char(8) NOT NULL,
  created_at  timestamptz NOT NULL DEFAULT now()
);

ALTER TABLE customers ENABLE ROW LEVEL SECURITY;
CREATE POLICY tenant_only ON customers
  USING (tenant_id = current_setting('app.tenant_id')::uuid);
