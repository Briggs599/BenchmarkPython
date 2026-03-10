'''
OWASP Benchmark for Python v0.1

This file is part of the Open Web Application Security Project (OWASP) Benchmark Project.
For details, please see https://owasp.org/www-project-benchmark.

The OWASP Benchmark is free software: you can redistribute it and/or modify it under the terms
of the GNU General Public License as published by the Free Software Foundation, version 3.

The OWASP Benchmark is distributed in the hope that it will be useful, but WITHOUT ANY
WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR
PURPOSE. See the GNU General Public License for more details.

  Author: Theo Cartsonis
  Created: 2025
'''

import os
from flask import redirect, url_for, request, make_response, render_template
from werkzeug.utils import secure_filename
from helpers.utils import escape_for_html

def init(app):

	@app.route('/benchmark/pathtraver-00/BenchmarkTest00177', methods=['GET'])
	def BenchmarkTest00177_get():
		return BenchmarkTest00177_post()

	@app.route('/benchmark/pathtraver-00/BenchmarkTest00177', methods=['POST'])
	def BenchmarkTest00177_post():
		RESPONSE = ""

		values = request.form.getlist("BenchmarkTest00177")
		param = ""
		if values:
			param = values[0]

		import helpers.ThingFactory
		
		thing = helpers.ThingFactory.createThing()
		bar = thing.doSomething(param)

		import helpers.utils

		try:
			safeBar = secure_filename(bar)
			fileName = os.path.join(helpers.utils.TESTFILES_DIR, safeBar)
			# Validate the resolved path stays within TESTFILES_DIR
			abs_testfiles_dir = os.path.abspath(helpers.utils.TESTFILES_DIR)
			abs_filename = os.path.abspath(fileName)
			if os.path.commonprefix([abs_filename, abs_testfiles_dir]) != abs_testfiles_dir:
				raise IOError("Invalid path: attempted path traversal")
			fd = open(fileName, 'wb')
			RESPONSE += (
				f'Now ready to write to file: {escape_for_html(fileName)}'
			)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{escape_for_html(fileName)}\': '
				f'{escape_for_html(e.strerror)}'
			)
		finally:
			try:
				if fd is not None:
					fd.close()
			except IOError:
				pass # "// we tried..."

		return RESPONSE

